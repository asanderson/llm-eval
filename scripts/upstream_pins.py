#!/usr/bin/env python3
"""Nightly check of catalog/installers.json against upstream, with optional bump.

  python3 scripts/upstream_pins.py                       report only
  python3 scripts/upstream_pins.py --apply               rewrite the catalog (and docs that spell a pin)
  python3 scripts/upstream_pins.py --summary FILE        write the Markdown pull request body
  python3 scripts/upstream_pins.py --issue-summary FILE  write the tracking-issue body (same pin table and
                                                         decisions, without the sections about the PR's diff)
  python3 scripts/upstream_pins.py --github-output       append changed=/manual=/failed= to $GITHUB_OUTPUT
  python3 scripts/upstream_pins.py --strict              exit 1 when any resolver failed

What moves automatically (policy "bump"):
  * every exact PyPI pin (harness_packages, archive_packages, the pip recipes'
    packages, model_download_package): newest release on PyPI whose
    requires-python still admits the harness floor (3.11);
  * torch for the pip recipes that pin it: newest final release that the
    recipe's own wheel index on download.pytorch.org serves for the harness
    floor on both Windows and Linux x86_64. PyPI is not consulted, so a release
    the index never carried is not a pending decision, and the index itself
    (the CUDA variant) is a choice this check never changes;
  * ollama and koboldcpp: newest GitHub release; asset URLs follow the pinned
    filenames, byte counts come from the release metadata, sha256 from the
    release's checksum file when it publishes one (ollama) or from hashing the
    asset (koboldcpp);
  * llama.cpp and Strata: the commit behind the newest GitHub release tag (not
    branch HEAD, which moves many times a day); when no release exists the pin
    stays and a manual decision is raised, never a silent switch to HEAD. A
    pin that the owner set by hand to a later commit than the newest release
    is named in the catalog's held_pins, with the date and the reason. Such a
    pin is held, not moved back: it stays until a release passes it, which
    also ends the hold. A held pin that is on another line of history than the
    newest release, or that upstream no longer knows, is a manual decision;
  * ik_llama.cpp: the default branch HEAD, because upstream publishes no
    release to follow (HEAD_FOLLOWERS);
  * LM Studio: newest version in the winget-pkgs manifest tree; the Windows
    installer sha256 and release date come from that manifest, the Linux
    AppImage keeps sha256 null (the vendor publishes none).

What is only reported (policy "report"): LiveBench, which is pinned to a
reviewed v1 commit. Drift from v1-final lands in the tracking issue, and
in the bump PR body when the same run opens or refreshes that PR.

Network goes through one Net object so tests can run offline with a fake.
GITHUB_TOKEN, when set, authenticates api.github.com calls (CI rate limits).
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog" / "installers.json"
PYTHON_FLOOR = (3, 11)
PIN = re.compile(r"^([A-Za-z0-9_.-]+)==([A-Za-z0-9.+_-]+)$")
GITHUB_REPO = re.compile(r"^https://github\.com/([^/]+/[^/]+?)(?:\.git)?$")
# The anchor text of one wheel in a download.pytorch.org listing, for example
# torch-2.11.0+cu128-cp311-cp311-win_amd64.whl (PEP 503: the anchor text is the
# file name; PEP 427: a build tag may sit between the version and the Python
# tag). Plain X.Y.Z releases only: a dev, rc or post version does not match.
TORCH_WHEEL = re.compile(r">\s*torch-(\d+(?:\.\d+)+)(?:\+[A-Za-z0-9.]+)?(?:-\d\w*)?-(cp\d+)-[A-Za-z0-9_]+-([A-Za-z0-9_.]+)\.whl\s*<")
# Release tags are upstream-controlled text that lands in the catalog, the PR body and the tracking issue.
SAFE_TAG = re.compile(r"[A-Za-z0-9][A-Za-z0-9._+-]*")
# Reviewed-commit pins: report tag drift, never rewrite.
REPORT_ONLY_SOURCES = ("livebench",)
# Source pins that follow the default branch HEAD because upstream publishes no
# release to follow. Every other source pin follows its newest release tag; when
# that release goes missing the pin stays and a manual decision is raised, never
# a silent switch to HEAD.
HEAD_FOLLOWERS = ("ik_llama.cpp",)
# What an entry of the catalog's held_pins holds. Both values reach the pull request body and the tracking issue.
HOLD_SINCE = re.compile(r"\d{4}-\d{2}-\d{2}")
HOLD_REASON = re.compile(r"[A-Za-z0-9][A-Za-z0-9 .,;:()/_+-]{0,199}")
# Files outside the catalog that spell the LM Studio app version, and the words in which they name the pin. Any other
# mention in them is of the version that a run or a check of a certain day used, which no bump changes.
LMSTUDIO_MENTIONS = ("docs/PLATFORMS.md", "docs/READINESS.md")
LMSTUDIO_PIN_FORMS = ("LMStudio --version {}", "pins app version `{}`")


def vtuple(version: str):
    """Order versions like 1.122.1, 0.7.0.post4, 0.4.26+4, b7000, v0.35.1."""
    cleaned = version.lstrip("vVbB")
    parts = []
    for piece in re.split(r"[.+-]", cleaned):
        m = re.match(r"^(post|rc|a|b|dev)?(\d+)$", piece)
        if m:
            parts.append((1 if m.group(1) in (None, "post") else 0, int(m.group(2))))
        elif piece:
            parts.append((0, piece))
    return tuple(parts)


def newer(candidate: str, pinned: str) -> bool:
    return vtuple(candidate) > vtuple(pinned)


def admits_python(requires_python, floor=PYTHON_FLOOR) -> bool:
    """True unless a '>=X.Y' / '>X.Y' specifier excludes the harness floor."""
    if not requires_python:
        return True
    for spec in requires_python.split(","):
        spec = spec.strip()
        m = re.match(r"^(>=|>)\s*(\d+)\.(\d+)", spec)
        if not m:
            continue
        bound = (int(m.group(2)), int(m.group(3)))
        if (m.group(1) == ">=" and floor < bound) or (m.group(1) == ">" and floor <= bound):
            return False
    return True


def served_torch(listing: str, floor=PYTHON_FLOOR) -> set:
    """Final torch releases one wheel index serves for the harness floor on both Windows and Linux x86_64."""
    python_tag = f"cp{floor[0]}{floor[1]}"
    windows, linux = set(), set()
    for version, tag, platform in TORCH_WHEEL.findall(listing):
        if tag != python_tag:
            continue
        if platform == "win_amd64":
            windows.add(version)
        elif platform.startswith(("manylinux", "linux")) and platform.endswith("x86_64"):
            linux.add(version)
    return windows & linux


class Net:
    """All upstream access. Replaced by a fake in tests."""

    def __init__(self, token=None):
        self.token = token or os.environ.get("GITHUB_TOKEN")

    def _open(self, url, accept=None):
        headers = {"User-Agent": "llm-eval upstream_pins"}
        if accept:
            headers["Accept"] = accept
        if self.token and url.startswith("https://api.github.com/"):
            headers["Authorization"] = f"Bearer {self.token}"
        req = urllib.request.Request(url, headers=headers)
        for attempt in range(5):
            try:
                return urllib.request.urlopen(req, timeout=120)
            except urllib.error.HTTPError as exc:
                if exc.code not in (429, 502, 503) or attempt == 4:
                    raise
                time.sleep(int(exc.headers.get("Retry-After") or 10 * (attempt + 1)))
        raise AssertionError("unreachable")

    def text(self, url: str) -> str:
        with self._open(url) as resp:
            return resp.read().decode("utf-8")

    def json(self, url: str):
        with self._open(url, accept="application/vnd.github+json") as resp:
            return json.loads(resp.read().decode("utf-8"))

    def sha256_of(self, url: str):
        """Stream a release asset; returns (hex digest, byte count)."""
        digest, size = hashlib.sha256(), 0
        with self._open(url) as resp:
            while True:
                chunk = resp.read(1 << 20)
                if not chunk:
                    break
                digest.update(chunk)
                size += len(chunk)
        return digest.hexdigest(), size

    # --- upstream views used by the resolvers -------------------------------
    def pypi(self, name: str):
        info = self.json(f"https://pypi.org/pypi/{name}/json")["info"]
        return info["version"], info.get("requires_python")

    def torch_listing(self, index_url: str) -> str:
        """The PEP 503 page that lists every torch wheel under one index."""
        return self.text(index_url.rstrip("/") + "/torch/")

    def release(self, repo: str) -> dict:
        return self.json(f"https://api.github.com/repos/{repo}/releases/latest")

    def tag_commit(self, repo: str, tag: str) -> str:
        ref = self.json(f"https://api.github.com/repos/{repo}/git/ref/tags/{tag}")["object"]
        if ref["type"] == "tag":  # annotated tag: one more hop to the commit
            ref = self.json(f"https://api.github.com/repos/{repo}/git/tags/{ref['sha']}")["object"]
        return ref["sha"]

    def head_commit(self, repo: str) -> str:
        return self.json(f"https://api.github.com/repos/{repo}/commits/HEAD")["sha"]

    def compare(self, repo: str, base: str, head: str) -> str:
        """Where the commit `head` stands relative to `base` in the repository's history: GitHub answers
        ahead, behind, identical or diverged."""
        return self.json(f"https://api.github.com/repos/{repo}/compare/{base}...{head}")["status"]

    def winget_versions(self, path="manifests/e/ElementLabs/LMStudio"):
        entries = self.json(f"https://api.github.com/repos/microsoft/winget-pkgs/contents/{path}")
        return [e["name"] for e in entries if e["type"] == "dir"]

    def winget_installer_yaml(self, version: str) -> str:
        quoted = urllib.request.quote(version, safe="")
        return self.text("https://raw.githubusercontent.com/microsoft/winget-pkgs/master/"
                         f"manifests/e/ElementLabs/LMStudio/{quoted}/ElementLabs.LMStudio.installer.yaml")


def parse_winget_installer(yaml_text: str):
    """(sha256 of the x64 installer, ReleaseDate) from a winget installer manifest (no PyYAML)."""
    date = re.search(r"^ReleaseDate:\s*['\"]?(\d{4}-\d{2}-\d{2})", yaml_text, re.M)
    sha = None
    for block in re.split(r"^\s*-\s+(?=Architecture:)", yaml_text, flags=re.M)[1:]:
        m = re.search(r"InstallerSha256:\s*([0-9A-Fa-f]{64})", block)
        if re.match(r"Architecture:\s*x64", block) and m:
            sha = m.group(1).lower()
            break
    if sha is None:  # single-installer manifest without a per-architecture list
        m = re.search(r"InstallerSha256:\s*([0-9A-Fa-f]{64})", yaml_text)
        sha = m.group(1).lower() if m else None
    return sha, (date.group(1) if date else None)


def checksum_lines(text: str) -> dict:
    """filename -> sha256 from a `sha256sum`-style listing (paths may carry ./)."""
    out = {}
    for line in text.splitlines():
        m = re.match(r"^([0-9A-Fa-f]{64})\s+\*?(?:\./)?(\S+)$", line.strip())
        if m:
            out[m.group(2)] = m.group(1).lower()
    return out


class Row:
    def __init__(self, name, pinned, policy):
        self.name, self.pinned, self.policy = name, pinned, policy
        self.latest, self.status, self.detail = None, "pending", ""
        self.changed = False

    def done(self, latest, status, detail=""):
        self.latest, self.status, self.detail = latest, status, detail
        return self


def resolve_pip_pin(net: Net, pin: str, row: Row):
    name, pinned = PIN.match(pin).groups()
    latest, requires = net.pypi(name)
    if not newer(latest, pinned):
        row.done(latest, "current")
        return pin
    if not admits_python(requires):
        row.done(latest, "manual", f"requires-python `{requires}` drops the harness floor {PYTHON_FLOOR[0]}.{PYTHON_FLOOR[1]}")
        return pin
    row.done(latest, "bump")
    return f"{name}=={latest}"


def bump_pip_lists(net: Net, catalog: dict, rows: list):
    """Rewrite every exact PyPI pin in place; returns True when any moved."""
    moved = False

    def visit(container, key, label):
        nonlocal moved
        value = container[key]
        if isinstance(value, str):
            row = Row(label, value.split("==", 1)[1], "bump")
            rows.append(row)
            try:
                new = resolve_pip_pin(net, value, row)
            except Exception as exc:  # noqa: BLE001 - reported, never fatal
                row.done(None, "failed", str(exc))
                return
            if new != value:
                container[key] = new
                row.changed = moved = True
            return
        for index, pin in enumerate(value):
            row = Row(f"{label} {pin.split('==', 1)[0]}", pin.split("==", 1)[1], "bump")
            rows.append(row)
            try:
                new = resolve_pip_pin(net, pin, row)
            except Exception as exc:  # noqa: BLE001
                row.done(None, "failed", str(exc))
                continue
            if new != pin:
                value[index] = new
                row.changed = moved = True

    visit(catalog, "harness_packages", "harness")
    visit(catalog, "archive_packages", "archive")
    for platform, recipe in catalog["platforms"].items():
        if recipe.get("kind") == "pip":
            visit(recipe, "packages", platform)
    visit(catalog, "model_download_package", "model download")
    return moved


def bump_torch(net: Net, catalog: dict, rows: list) -> bool:
    """torch: the newest release the recipe's own wheel index serves; PyPI is not consulted."""
    moved = False
    for platform, recipe in catalog["platforms"].items():
        if "torch" not in recipe:
            continue
        row = Row(f"{platform} torch", recipe["torch"], "bump")
        rows.append(row)
        try:
            served = served_torch(net.torch_listing(recipe["torch_index"]))
            if not served:
                raise ValueError(f"no torch wheel for the harness floor on Windows and Linux x86_64 at `{recipe['torch_index']}`")
            latest = max(served, key=vtuple)
            if newer(latest, recipe["torch"]):
                recipe["torch"] = latest
                row.done(latest, "bump")
                row.changed = moved = True
            elif newer(recipe["torch"], latest):
                row.done(latest, "manual", f"pinned release is newer than anything `{recipe['torch_index']}` serves")
            else:
                row.done(latest, "current")
        except Exception as exc:  # noqa: BLE001
            row.done(None, "failed", str(exc))
    return moved


def checked_tag(release: dict) -> str:
    """The release tag, when it is made only of characters that are safe in the catalog, a URL and Markdown."""
    tag = release["tag_name"]
    if not SAFE_TAG.fullmatch(tag):
        raise ValueError("the newest release tag has characters outside A-Z a-z 0-9 . _ + -; not following it")
    return tag


def bump_release_assets(net: Net, platform: str, recipe: dict, rows: list, checksum_asset=None) -> bool:
    """ollama / koboldcpp: newest release, same asset filenames, fresh bytes and sha256."""
    repo = GITHUB_REPO.match(recipe["assets"]["linux"]["url"].split("/releases/")[0]).group(1)
    row = Row(platform, recipe["version"], "bump")
    rows.append(row)
    try:
        release = net.release(repo)
        tag = checked_tag(release)
        version = tag.lstrip("v")
        if not newer(version, recipe["version"]):
            row.done(version, "current")
            return False
        by_name = {a["name"]: a for a in release.get("assets", [])}
        missing = [a["filename"] for a in recipe["assets"].values() if a["filename"] not in by_name]
        if missing:
            row.done(version, "manual", f"release {tag} lacks {', '.join(missing)}")
            return False
        published = {}
        if checksum_asset and checksum_asset in by_name:
            published = checksum_lines(net.text(by_name[checksum_asset]["browser_download_url"]))
        for os_id, asset in recipe["assets"].items():
            meta = by_name[asset["filename"]]
            url = meta["browser_download_url"]
            if asset["filename"] in published:
                sha, size = published[asset["filename"]], meta["size"]
            else:
                sha, size = net.sha256_of(url)
                if size != meta["size"]:
                    raise ValueError(f"{asset['filename']}: downloaded {size} bytes, release metadata says {meta['size']}")
            asset.update(url=url, sha256=sha, bytes=size)
        recipe["version"] = version
        row.done(version, "bump")
        row.changed = True
        return True
    except Exception as exc:  # noqa: BLE001
        row.done(None, "failed", str(exc))
        return False


def held_pin(net: Net, repo: str, release_commit: str, pinned: str, hold) -> tuple:
    """What to do with a pin that catalog["held_pins"] names, as (status, detail): "held" keeps it, "manual" keeps it
    and asks the owner, "bump" lets it follow the newest release again. The pin is compared as seen from the release:
    GitHub answers ahead when the pin is the later commit."""
    if (not isinstance(hold, dict) or set(hold) != {"since", "reason"} or not isinstance(hold["since"], str)
            or not HOLD_SINCE.fullmatch(hold["since"]) or not isinstance(hold["reason"], str) or not HOLD_REASON.fullmatch(hold["reason"])):
        return "manual", "its entry in held_pins needs `since` (YYYY-MM-DD) and a plain-text `reason`, and nothing else"
    try:
        standing = net.compare(repo, release_commit, pinned)
    except urllib.error.HTTPError as exc:
        if exc.code != 404:
            raise
        return "manual", ("held, but upstream does not know the pinned commit, or it shares no history with the newest release; "
                          "moving the pin is the owner's call")
    if standing == "ahead":
        return "held", f"since {hold['since']} ({hold['reason']}): a later commit than the newest release, it stays until a release passes it"
    if standing == "behind":
        return "bump", ""
    return "manual", (f"held, and {standing} relative to the newest release, not behind it: it is on another line of history, "
                      "and moving the pin is the owner's call")


def bump_source_revision(net: Net, platform: str, recipe: dict, rows: list, held=None) -> bool:
    """llama.cpp / Strata: the commit behind the newest release tag. ik_llama.cpp: the default branch HEAD.

    `held` is the catalog's held_pins. A release follower named there was set by hand to a later commit than the newest
    release, for a model that the release cannot load yet; taking the release would move it back and lose that model.
    Its hold ends, and its entry is removed, once the newest release is the pinned commit or a later one."""
    repo = GITHUB_REPO.match(recipe["repository"]).group(1)
    row = Row(platform, recipe["revision"][:12], "bump")
    rows.append(row)
    try:
        if platform in HEAD_FOLLOWERS:
            commit = net.head_commit(repo)
            latest = f"HEAD ({commit[:12]})"
        else:
            try:
                tag = checked_tag(net.release(repo))
            except urllib.error.HTTPError as exc:
                if exc.code != 404:
                    raise
                # No GitHub release to follow. Moving to HEAD is the owner's call, never automatic.
                row.done("no release", "manual", "no GitHub release to follow (or the repository is gone or private); the pin stays until one exists or the source joins HEAD_FOLLOWERS")
                return False
            commit = net.tag_commit(repo, tag)
            latest = f"{tag} ({commit[:12]})"
        holds = platform not in HEAD_FOLLOWERS and isinstance(held, dict) and platform in held
        if commit == recipe["revision"]:
            if holds:      # the newest release is the held commit itself: nothing is left to hold
                del held[platform]
            row.done(latest, "current")
            return False
        if holds:
            status, detail = held_pin(net, repo, commit, recipe["revision"], held[platform])
            if status != "bump":
                row.done(latest, status, detail)
                return False
            del held[platform]      # a release has passed the held commit: the pin follows releases again
        recipe["revision"] = commit
        row.done(latest, "bump")
        row.changed = True
        return True
    except Exception as exc:  # noqa: BLE001
        row.done(None, "failed", str(exc))
        return False


def report_tag_drift(net: Net, label: str, source: dict, tag: str, rows: list):
    repo = GITHUB_REPO.match(source["repository"]).group(1)
    row = Row(label, source["revision"][:12], "report")
    rows.append(row)
    try:
        revision = net.tag_commit(repo, tag)
        if not re.fullmatch(r"[0-9a-f]{40}", revision):
            raise ValueError("expected a full Git commit SHA")
        latest = f"{tag} ({revision[:12]})"
        if revision == source["revision"]:
            row.done(latest, "current")
        else:
            row.done(latest, "manual", f"reviewed-commit pin; re-review {tag} before moving it")
    except Exception as exc:  # noqa: BLE001
        row.done(None, "failed", f"could not resolve {tag}: {exc}")


def lmstudio_urls(recipe: dict, version: str) -> dict:
    """The vendor spells 0.4.26+4 as 0.4.26-4 in paths and filenames."""
    old, new = recipe["version"].replace("+", "-"), version.replace("+", "-")
    out = {}
    for os_id, asset in recipe["assets"].items():
        out[os_id] = {"url": asset["url"].replace(old, new), "filename": asset["filename"].replace(old, new)}
    return out


def bump_lmstudio(net: Net, recipe: dict, rows: list) -> bool:
    row = Row("lmstudio", recipe["version"], "bump")
    rows.append(row)
    try:
        versions = [v for v in net.winget_versions() if re.match(r"^\d+\.\d+\.\d+(\+\d+)?$", v)]
        latest = max(versions, key=vtuple)
        if not newer(latest, recipe["version"]):
            row.done(latest, "current")
            return False
        sha, date = parse_winget_installer(net.winget_installer_yaml(latest))
        if not sha:
            row.done(latest, "manual", "winget manifest carries no x64 InstallerSha256")
            return False
        urls = lmstudio_urls(recipe, latest)
        for os_id, asset in recipe["assets"].items():
            asset.update(urls[os_id])
        recipe["assets"]["windows"]["sha256"] = sha
        recipe["assets"]["windows"]["sha256_source"] = ("https://github.com/microsoft/winget-pkgs/blob/master/manifests/e/"
                                                        f"ElementLabs/LMStudio/{urllib.request.quote(latest, safe='')}/ElementLabs.LMStudio.installer.yaml")
        recipe["version"] = latest
        if date:
            recipe["release_date"] = date
        row.done(latest, "bump")
        row.changed = True
        return True
    except Exception as exc:  # noqa: BLE001
        row.done(None, "failed", str(exc))
        return False


def rewrite_mentions(root: pathlib.Path, old: str, new: str, files=LMSTUDIO_MENTIONS, forms=LMSTUDIO_PIN_FORMS) -> list:
    """Move the pin where `files` name it in one of `forms`; stale_mentions reports what still spells `old`."""
    changed = []
    for rel in files:
        path = root / rel
        if not path.is_file():
            continue
        text = moved = path.read_text(encoding="utf-8")
        for form in forms:
            moved = moved.replace(form.format(old), form.format(new))
        if moved != text:
            path.write_text(moved, encoding="utf-8")
            changed.append(rel)
    return changed


# Files whose mention of a pin is about the resolver itself, not the pinned software.
MENTION_SKIP = ("scripts/upstream_pins.py", "tests/test_upstream_pins.py")


def stale_mentions(root: pathlib.Path, old: str, skip=MENTION_SKIP) -> list:
    """Tracked text files that still spell `old` after a bump (docs, README, tests, scripts, source).

    A test that fakes `ollama --version` with a literal, or a doc that quotes a version,
    is exactly what makes a bump pull request fail or lie; name it in the PR body.
    """
    hits = []
    for pattern in ("README.md", "docs/*.md", "tests/*.py", "src/**/*.py", "scripts/**/*.py", "scripts/**/*.sh", "scripts/**/*.ps1"):
        for path in sorted(root.glob(pattern)):
            rel = path.relative_to(root).as_posix()
            if rel in skip:
                continue
            if old in path.read_text(encoding="utf-8", errors="replace"):
                hits.append(rel)
    return hits


def run(net: Net, root: pathlib.Path, apply: bool, today: str):
    catalog_path = root / "catalog" / "installers.json"
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    before = json.dumps(catalog, indent=2)
    rows, touched = [], []
    old_lmstudio = catalog["platforms"]["lmstudio"]["version"]

    bump_pip_lists(net, catalog, rows)
    bump_torch(net, catalog, rows)
    platforms = catalog["platforms"]
    bump_release_assets(net, "ollama", platforms["ollama"], rows, checksum_asset="sha256sum.txt")
    bump_release_assets(net, "koboldcpp", platforms["koboldcpp"], rows)
    for name in ("llama.cpp", "ik_llama.cpp", "strata"):
        bump_source_revision(net, name, platforms[name], rows, catalog.get("held_pins"))
    if catalog.get("held_pins") == {}:      # the last hold has ended
        del catalog["held_pins"]
    bump_lmstudio(net, platforms["lmstudio"], rows)
    report_tag_drift(net, "livebench", catalog["livebench"], "v1-final", rows)

    after = json.dumps(catalog, indent=2)
    changed = after != before
    stale = []
    if not apply:  # report mode: nothing was bumped, only found
        for row in rows:
            row.changed = False
    if changed:
        catalog["checked_on"] = today
        if apply:
            catalog_path.write_text(json.dumps(catalog, indent=2) + "\n", encoding="utf-8")
            touched.append("catalog/installers.json")
            new_lmstudio = catalog["platforms"]["lmstudio"]["version"]
            if new_lmstudio != old_lmstudio:
                touched += rewrite_mentions(root, old_lmstudio, new_lmstudio)
            # Every replaced pin (version or revision) that a doc, test or script still spells out.
            replaced = sorted({r.pinned for r in rows if r.changed and len(r.pinned) >= 5})
            stale = [(rel, old) for old in replaced for rel in stale_mentions(root, old)]
    manual = [r for r in rows if r.status == "manual"]
    failures = [r for r in rows if r.status == "failed"]
    return {"rows": rows, "changed": changed, "applied": apply and changed, "touched": touched,
            "manual": manual, "failures": failures, "stale": stale}


def markdown_summary(result: dict, issue: bool = False) -> str:
    """The pull request body; with issue=True the tracking-issue body, which leaves out
    the sections that only describe the pull request's diff."""
    lines = ["## Upstream pin check", "", "| Pin | Pinned | Upstream | Result |", "|---|---|---|---|"]
    for r in result["rows"]:
        verdict = {"current": "current", "bump": "bumped" if r.changed else "bump available", "held": f"held: {r.detail}",
                   "manual": f"manual: {r.detail}", "failed": f"resolver failed: {r.detail}"}[r.status]
        lines.append(f"| {r.name} | `{r.pinned}` | `{r.latest or '?'}` | {verdict} |")
    if result["touched"] and not issue:
        lines += ["", "### Files rewritten", ""] + [f"- `{f}`" for f in result["touched"]]
        lines += ["", "Recipe pins only: the target-laptop gate (`docs/WORKFLOWS.md`) still decides whether a bump is usable.",
                  "koboldcpp hashes are computed from the downloaded assets; ollama hashes come from the release's `sha256sum.txt`."]
    if result["manual"]:
        lines += ["", "### Needs a manual decision", ""] + [f"- **{r.name}**: pinned `{r.pinned}`, upstream `{r.latest}`: {r.detail}" for r in result["manual"]]
    if result["stale"] and not issue:
        lines += ["", "### Still spells a replaced pin (refresh by hand, or a test will keep asserting the old one; the version of a dated run stays)", ""]
        lines += [f"- `{rel}`: still names `{old}`" for rel, old in result["stale"]]
    if result["failures"]:
        lines += ["", "### Resolver failures", ""] + [f"- **{r.name}**: {r.detail}" for r in result["failures"]]
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--apply", action="store_true", help="rewrite catalog/installers.json and docs when upstream moved")
    ap.add_argument("--summary", metavar="FILE", help="write the Markdown pull request body here")
    ap.add_argument("--issue-summary", metavar="FILE", help="write the Markdown tracking-issue body here")
    ap.add_argument("--github-output", action="store_true", help="append changed=/manual=/failed= to $GITHUB_OUTPUT")
    ap.add_argument("--strict", action="store_true", help="exit 1 if any resolver failed")
    args = ap.parse_args()
    result = run(Net(), ROOT, args.apply, dt.date.today().isoformat())
    for r in result["rows"]:
        verdict = "bumped" if r.changed else {"bump": "bump available"}.get(r.status, r.status)
        print(f"{r.name:28} {r.pinned:>16} -> {str(r.latest):<16} {verdict}" + (f"  ({r.detail})" if r.detail else ""),
              flush=True)  # keep the table ahead of the stderr verdict in CI logs
    if args.summary:
        pathlib.Path(args.summary).write_text(markdown_summary(result), encoding="utf-8")
    if args.issue_summary:
        pathlib.Path(args.issue_summary).write_text(markdown_summary(result, issue=True), encoding="utf-8")
    if args.github_output and os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as fh:
            fh.write(f"changed={'true' if result['applied'] else 'false'}\n")
            fh.write(f"manual={'true' if result['manual'] else 'false'}\n")
            fh.write(f"failed={'true' if result['failures'] else 'false'}\n")
    if result["failures"]:
        print(f"{len(result['failures'])} resolver(s) failed", file=sys.stderr)
        return 1 if args.strict else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
