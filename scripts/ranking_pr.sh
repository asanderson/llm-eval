#!/usr/bin/env bash
# Only the final publication step receives the same write token as the pin workflows.
set -euo pipefail
: "${GH_TOKEN:?Set UPSTREAM_BUMP_TOKEN with contents and pull requests write permission}"
branch=auto/experiment-rankings
page=docs/RANKINGS.md
title="Update the top five model and server combinations"
gh auth setup-git
git config user.name 'github-actions[bot]'
git config user.email '41898282+github-actions[bot]@users.noreply.github.com'

# Do not publish a stale checkout or overwrite a competing push on the automation branch.
base_sha=$(git rev-parse HEAD)
remote_base=$(git ls-remote origin "refs/heads/$BASE" | cut -f1)
if [[ "$base_sha" != "$remote_base" ]]; then
  echo "::error::The default branch changed during generation. Rerun the refresh."
  exit 1
fi
existing=$(gh api --method GET "repos/$GITHUB_REPOSITORY/pulls" \
  -f state=open -f base="$BASE" -f head="$GITHUB_REPOSITORY_OWNER:$branch" --jq '.[0].number // empty')
old=$(git ls-remote origin "refs/heads/$branch" | cut -f1)
if [[ -n "$old" ]]; then
  git fetch -q origin "refs/heads/$branch"
  if [[ "$(git rev-parse FETCH_HEAD)" != "$old" ]]; then
    echo "::error::The rankings branch changed during the refresh."
    exit 1
  fi
  if [[ -n "$existing" && "$(git rev-parse "FETCH_HEAD:$page")" == "$(git hash-object "$page")" ]]; then
    echo "PR #$existing already has these rankings." >> "$GITHUB_STEP_SUMMARY"
    exit 0
  fi
fi

git switch --no-track -c "$branch"
git add -- "$page"
git commit -m "$title" -- "$page"
git push --force-with-lease="refs/heads/$branch:$old" origin "HEAD:refs/heads/$branch"
if [[ -n "$existing" ]]; then
  echo "Updated PR #$existing." >> "$GITHUB_STEP_SUMMARY"
else
  gh pr create --base "$BASE" --head "$branch" --title "$title" \
    --body 'New published results changed the experiment rankings. Review the affected workloads, scores, timings and linked jobs in docs/RANKINGS.md. The workflow verified the archive and regenerated the guide twice. Only the guide is included.' \
    | tee -a "$GITHUB_STEP_SUMMARY"
fi
