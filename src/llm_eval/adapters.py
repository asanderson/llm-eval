"""Bounded streaming clients. Network access is limited to literal loopback IPs."""
from __future__ import annotations

import http.client
import ipaddress
import json
import os
import socket
import threading
import time
from urllib.parse import urlsplit

MAX_RESPONSE_BYTES = 16 * 1024 * 1024
MAX_LINE_BYTES = 1024 * 1024

# How a request asks for sampling: `engine` sends nothing beyond the seed and temperature, so each server applies its own
# defaults; `greedy` (temperature 0 only) also sends the platform's penalty fields at their neutral values. At temperature
# 0 these servers keep the most likely token after their penalties, so top-k, top-p and min-p never change a reply; a
# penalty can, and on llama.cpp so can the DRY and XTC samplers (below). The defaults differ: LM Studio 0.4.30+2 applies a
# repeat penalty of 1.1 (its global default), Ollama 0.40.21 and KoboldCpp 1.126.1 none. Ollama takes the fields inside
# `options`. KoboldCpp applies the largest of `rep_pen`, `repeat_penalty` and `repetition_penalty` (each 1.0 when absent)
# and reads `frequency_penalty` only in place of an absent `presence_penalty`, so it gets every alias: a penalty set
# elsewhere then collides.
# llama-server, checked at llama.cpp 1579b0254527 and ik_llama.cpp 0af42f7cc83f, is neutral as built (repeat penalty 1.0,
# presence and frequency 0, DRY and XTC off) and reads `repeat_penalty`, `presence_penalty`, `frequency_penalty`,
# `dry_multiplier` and `xtc_probability` beside the other fields: in the request parsing of llama.cpp
# (tools/server/server-schema.cpp, where `repetition_penalty` is an alias of `repeat_penalty`) and of ik_llama.cpp
# (launch_slot_with_task in examples/server/server-context.cpp). The fields are sent all the same, so that a run recorded
# as `greedy` means these values whatever the server's defaults: both servers take their default repeat penalty and XTC
# probability from a GGUF's `general.sampling.*` metadata when the command line sets none, a launch flag or llama.cpp's
# config.ini can switch DRY or XTC on, and llama.cpp runs both before its temperature-0 pick (XTC can drop the most likely
# token). A DRY multiplier or XTC probability of 0 switches that sampler off. ik_llama.cpp skips both at temperature 0.
SAMPLING_MODES = ("engine", "greedy")
GREEDY_PENALTIES = {
    "ollama": {"repeat_penalty": 1.0, "presence_penalty": 0.0, "frequency_penalty": 0.0},
    "lmstudio": {"repeat_penalty": 1.0, "presence_penalty": 0.0, "frequency_penalty": 0.0},
    "koboldcpp": {"rep_pen": 1.0, "repeat_penalty": 1.0, "repetition_penalty": 1.0, "presence_penalty": 0.0,
                  "frequency_penalty": 0.0},
    "llama.cpp": {"repeat_penalty": 1.0, "presence_penalty": 0.0, "frequency_penalty": 0.0, "dry_multiplier": 0.0,
                  "xtc_probability": 0.0},
    "ik_llama.cpp": {"repeat_penalty": 1.0, "presence_penalty": 0.0, "frequency_penalty": 0.0, "dry_multiplier": 0.0,
                     "xtc_probability": 0.0},
}
# Every field `greedy` sets on some platform (penalties, and the DRY and XTC switches of llama-server): with `greedy`,
# `request_options` may set none of them, on any platform.
PENALTY_FIELDS = frozenset(name for penalties in GREEDY_PENALTIES.values() for name in penalties)


def sampling_fields(mode, platform, temperature, request_options=None) -> dict:
    """The request fields of sampling `mode` on `platform` (`SAMPLING_MODES`): none for `engine`; for `greedy`, the
    platform's neutral fields (`GREEDY_PENALTIES`), which a temperature other than 0, another platform, or
    `request_options` that set any of these fields (`PENALTY_FIELDS`) refuse. `platform` None checks the mode and
    temperature only (a fixture case, which sends nothing)."""
    if mode not in SAMPLING_MODES:
        raise ValueError("sampling must be one of: " + ", ".join(SAMPLING_MODES))
    if mode == "engine":
        return {}
    if type(temperature) not in (int, float) or temperature != 0:
        raise ValueError("sampling greedy needs temperature 0")
    if PENALTY_FIELDS & set(request_options or {}):
        raise ValueError("sampling greedy sends its own penalty and sampler fields: request_options may not set "
                         + ", ".join(sorted(PENALTY_FIELDS & set(request_options))))
    if platform is None:
        return {}
    if platform not in GREEDY_PENALTIES:
        raise ValueError("sampling greedy is defined for the platforms: " + ", ".join(sorted(GREEDY_PENALTIES)))
    return dict(GREEDY_PENALTIES[platform])


# What a run config records for speculative decoding switched off; any other text describes the setting in use. Some servers
# draft by themselves: LM Studio with the MTP head of some GGUF files, Ollama with the packages of its library that ask for it.
DRAFTS_OFF = "disabled"
DRAFTS_OFF_LOOKALIKES = frozenset({"", "disabled", "disable", "off", "none", "no", "never", "false", "0"})


def drafts_off(config, missing=False) -> bool:
    """True when `config` records `speculative_decoding` as `disabled`, False when it describes the setting in use, `missing`
    when it records nothing. A value that only reads like off (another spelling or letter case, null, a boolean) is refused:
    the server would draft while the record says that it did not."""
    if "speculative_decoding" not in config:
        return missing
    value = config["speculative_decoding"]
    if value == DRAFTS_OFF:
        return True
    if not isinstance(value, str) or value.strip().lower() in DRAFTS_OFF_LOOKALIKES:
        raise ValueError("speculative_decoding must be `disabled` or describe the setting used")
    return False


def ollama_load_options(config) -> dict:
    """The request options that decide how Ollama loads the model. It loads the model again for a request that differs in one
    of them, so every request of a run carries the same."""
    return {"num_ctx": config["context_tokens"], **({"draft_num_predict": 0} if drafts_off(config) else {})}


def endpoint_parts(url):
    # urlsplit lowercases the scheme and drops whitespace and control characters: an endpoint has one spelling.
    if not isinstance(url, str) or not url.startswith("http://") or any(c <= " " or c == "\x7f" for c in url):
        raise ValueError("Use an http loopback endpoint written as http://ADDRESS[:PORT][/PATH] without whitespace")
    parts = urlsplit(url)
    if parts.username or parts.password or parts.query or parts.fragment:
        raise ValueError("Use an http loopback endpoint without embedded credentials, query or fragment")
    try:
        address = ipaddress.ip_address(parts.hostname or "")
    except ValueError as exc:
        raise ValueError("Use a literal loopback address, e.g. 127.0.0.1 (DNS is not used)") from exc
    if not address.is_loopback:
        raise ValueError("Remote endpoints are disabled: this project measures self-hosted local inference")
    try:
        port = parts.port
    except ValueError as exc:
        raise ValueError("Endpoint port must be between 1 and 65535") from exc
    # IPv6 loopback is ::1 alone: no IPv4-mapped, scoped or expanded form, whatever the Python version calls loopback.
    plain = address.version == 4 or address == ipaddress.IPv6Address("::1")
    host = f"[{address}]" if address.version == 6 else str(address)
    if not plain or port == 0 or parts.netloc != host + (f":{port}" if port else ""):
        raise ValueError("Write the endpoint address plainly, e.g. 127.0.0.1:8000 or [::1]:8000")
    return parts


def configured_endpoint(url, network=None):
    if not network or network.get('kind', 'local') == 'local':
        return endpoint_parts(url)
    parts = urlsplit(url)
    if network.get('kind') not in {'hosted', 'remote'} or parts.scheme != 'https':
        raise ValueError('Explicit remote deployments require HTTPS')
    if parts.username or parts.password or parts.query or parts.fragment:
        raise ValueError('Credentials, query and fragment are forbidden in endpoints')
    if not parts.hostname or parts.hostname not in network.get('allowed_hosts', []):
        raise ValueError('Endpoint hostname is not explicitly allowlisted')
    return parts


CONNECT_TIMEOUT_S = 30


class IncompleteStream(RuntimeError):
    """The stream ended without a completion marker or finish reason."""


class ToolCallRefused(ValueError):
    """A reply carried a tool call while the config sets `refuse_tool_calls`."""


class DraftsReported(RuntimeError):
    """The server counted draft tokens in a reply while the config records `speculative_decoding` as disabled."""


def request_events(url, payload, protocol, timeout_s, api_key_env=None, network=None, connect_timeout_s=None):
    parts = configured_endpoint(url, network)
    connection = http.client.HTTPSConnection if parts.scheme == 'https' else http.client.HTTPConnection
    conn = connection(parts.hostname, parts.port or (443 if parts.scheme == 'https' else 80),
                      timeout=min(timeout_s, connect_timeout_s or CONNECT_TIMEOUT_S))
    headers = {"Content-Type": "application/json", "Accept": "text/event-stream"}
    if api_key_env:
        key = os.environ.get(api_key_env)
        if not key:
            raise ValueError("Configured API key environment variable is unset")
        headers["Authorization"] = "Bearer " + key
    deadline = time.monotonic() + timeout_s
    expired = threading.Event()
    active_socket = [None]

    def abort():
        expired.set()
        sock = active_socket[0]
        if sock:
            try:
                sock.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
        conn.close()

    timer = threading.Timer(timeout_s, abort)
    timer.daemon = True
    timer.start()
    try:
        conn.connect()
        # The short timeout bounds the connect only. A backend that loads the model on the first request, or
        # prefills a long prompt on CPU, can stay silent far longer; the request deadline bounds those reads.
        conn.sock.settimeout(timeout_s)
        active_socket[0] = conn.sock
        conn.request("POST", parts.path or "/", body=json.dumps(payload).encode(), headers=headers)
        response = conn.getresponse()
        if response.status != 200:
            # Never save response bodies: they can echo tokens, prompts, or filesystem paths.
            raise RuntimeError(f"Backend HTTP status {response.status}; redirects are not followed")
        if protocol == 'json':
            body = response.read(MAX_RESPONSE_BYTES + 1)
            if expired.is_set() or time.monotonic() > deadline:
                raise TimeoutError('Decision exceeded request deadline')
            if len(body) > MAX_RESPONSE_BYTES:
                raise ValueError('Decision response exceeded size limit')
            yield json.loads(body)
            return
        total = 0
        data_lines = []
        while True:
            line = response.readline(MAX_LINE_BYTES + 1)
            if expired.is_set() or time.monotonic() > deadline:
                raise TimeoutError("Generation exceeded request deadline")
            if not line:
                break
            total += len(line)
            if len(line) > MAX_LINE_BYTES or total > MAX_RESPONSE_BYTES:
                raise ValueError("Backend response exceeded size limit")
            text = line.decode("utf-8").rstrip("\r\n")
            if protocol == "ollama":
                if text:
                    yield json.loads(text)
                continue
            if text.startswith("data:"):
                data_lines.append(text[5:].lstrip(" "))
            elif not text and data_lines:
                data = "\n".join(data_lines)
                data_lines = []
                if data == "[DONE]":
                    yield {"_done": True}
                    return
                yield json.loads(data)
        if data_lines:
            data = "\n".join(data_lines)
            if data == "[DONE]":
                yield {"_done": True}
            else:
                yield json.loads(data)
    except (OSError, http.client.HTTPException) as exc:
        if expired.is_set():
            raise TimeoutError("Generation exceeded request deadline") from exc
        raise
    finally:
        timer.cancel()
        conn.close()


def positive_count(value):
    return value if isinstance(value, int) and not isinstance(value, bool) and value >= 0 else None


class HTTPAdapter:
    def __init__(self, config):
        self.config = config
        self.protocol = config["protocol"]
        self.no_drafts = drafts_off(config)
        configured_endpoint(config["endpoint"], config.get("network"))

    def generate(self, messages, max_tokens, seed, temperature):
        c = self.config
        extra = c.get("request_options", {})
        if any(k in extra for k in ("model", "messages", "stream", "max_tokens", "options")):
            raise ValueError("request_options cannot override benchmark-controlled fields")
        sampling = c.get("sampling", {})      # `sampling_fields`: inside Ollama's options, else beside the other fields
        if sampling and PENALTY_FIELDS & set(extra):
            raise ValueError("sampling cannot override benchmark-controlled fields or request_options: a penalty or sampler field is set twice")
        if self.protocol == "ollama":
            options = {"num_predict": max_tokens, **ollama_load_options(c), "seed": seed, "temperature": temperature}
            if set(sampling) & set(options):
                raise ValueError("sampling cannot override benchmark-controlled fields")
            payload = {"model": c["served_model"], "messages": messages, "stream": True,
                       "options": {**options, **sampling}, **extra}
        else:
            payload = {"model": c["served_model"], "messages": messages, "stream": True,
                       "max_tokens": max_tokens, "seed": seed, "temperature": temperature, **extra}
            if set(sampling) & (set(payload) | {"stream_options"}):
                raise ValueError("sampling cannot override benchmark-controlled fields or request_options")
            payload.update(sampling)
            if c.get("request_usage", True):
                payload["stream_options"] = {"include_usage": True}
        start = time.perf_counter()
        first = first_visible = None
        content, reasoning = [], []
        input_tokens = output_tokens = drafts = None
        backend_decode_tps = backend_prefill_tps = backend_load_s = None
        done = False
        finish_reason = None
        refuse = c.get("refuse_tool_calls")
        for event in request_events(c["endpoint"], payload, self.protocol, c["timeout_s"], c.get("api_key_env"), c.get("network"),
                                    connect_timeout_s=c.get("connect_timeout_s")):
            if event.get("error"):
                raise RuntimeError("Backend reported an error (body omitted)")
            now = time.perf_counter()
            if self.protocol == "ollama":
                delta = event.get("message", {})
                if refuse and delta.get("tool_calls"):
                    raise ToolCallRefused("Reply carried a tool call")
                visible = delta.get("content", "") or ""
                hidden = delta.get("thinking", "") or ""
                done = done or event.get("done", False)
                if event.get("done"):
                    finish_reason = event.get("done_reason")
                    input_tokens = positive_count(event.get("prompt_eval_count"))
                    output_tokens = positive_count(event.get("eval_count"))
                    if event.get("eval_duration", 0) > 0 and output_tokens is not None:
                        backend_decode_tps = output_tokens * 1e9 / event["eval_duration"]
                    if event.get("prompt_eval_duration", 0) > 0 and input_tokens is not None:
                        backend_prefill_tps = input_tokens * 1e9 / event["prompt_eval_duration"]
                    if event.get("load_duration") is not None:
                        backend_load_s = event["load_duration"] / 1e9
            else:
                choices = event.get("choices", [])
                choice = choices[0] if choices else {}
                delta = choice.get("delta", {})
                if refuse and (delta.get("tool_calls") or delta.get("function_call")):
                    raise ToolCallRefused("Reply carried a tool call")
                visible = delta.get("content", "") or ""
                hidden = delta.get("reasoning_content", delta.get("reasoning", "")) or ""
                finish_reason = choice.get("finish_reason") or finish_reason
                done = done or event.get("_done", False) or finish_reason is not None
                usage = event.get("usage") or {}
                if usage.get("prompt_tokens") is not None:
                    input_tokens = positive_count(usage["prompt_tokens"])
                if usage.get("completion_tokens") is not None:
                    output_tokens = positive_count(usage["completion_tokens"])
                timings = event.get("timings", {})
                if timings.get("predicted_ms", 0) > 0:
                    backend_decode_tps = timings["predicted_n"] * 1000 / timings["predicted_ms"]
                if timings.get("prompt_ms", 0) > 0:
                    backend_prefill_tps = timings["prompt_n"] * 1000 / timings["prompt_ms"]
                # LM Studio's native /api/v0 responses report an explicit decode rate.
                stats = event.get("stats") if isinstance(event.get("stats"), dict) else {}
                rate = stats.get("tokens_per_second")
                # Draft tokens of speculative decoding: LM Studio counts them in `stats`, llama-server in `timings`.
                drafts = stats.get("total_draft_tokens_count") or timings.get("draft_n") or drafts
                if isinstance(rate, (int, float)) and not isinstance(rate, bool) and rate > 0:
                    backend_decode_tps = float(rate)
            if not isinstance(visible, str) or not isinstance(hidden, str):
                raise ValueError("Only text deltas are supported in the text benchmark")
            if (visible or hidden) and first is None:
                first = now - start
            if visible and first_visible is None:
                first_visible = now - start
            content.append(visible)
            reasoning.append(hidden)
        if not done:
            raise IncompleteStream("Incomplete stream: no completion marker or finish reason")
        if self.no_drafts and drafts:
            raise DraftsReported("The server used speculative decoding, but the run config records speculative_decoding as disabled")
        elapsed = time.perf_counter() - start
        return {"text": "".join(content), "reasoning_chars": sum(map(len, reasoning)),
                "elapsed_s": elapsed, "first_output_s": first, "first_visible_s": first_visible,
                "prompt_tokens": input_tokens, "completion_tokens": output_tokens,
                "token_count_source": "backend_usage" if output_tokens is not None else "unavailable",
                "output_tokens_per_wall_second": output_tokens / elapsed if output_tokens is not None else None,
                "backend_decode_tps": backend_decode_tps, "backend_prefill_tps": backend_prefill_tps,
                "backend_load_s": backend_load_s, "finish_reason": finish_reason}
