import json
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from unittest import mock

from llm_eval import adapters
from llm_eval.adapters import HTTPAdapter, endpoint_parts, request_events


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    mode = "openai"

    def log_message(self, *args):
        pass

    def do_POST(self):
        body = self.rfile.read(int(self.headers["Content-Length"]))
        if hasattr(type(self), "bodies"):
            type(self).bodies.append(json.loads(body))
        if self.mode == "late":
            time.sleep(.3)
        if self.mode == "redirect":
            self.send_response(302)
            self.send_header("Location", "http://example.com/")
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Connection", "close")
        self.end_headers()
        if self.mode == "slow":
            time.sleep(.3)
            return
        if self.mode == "ollama":
            events = [{"message": {"thinking": "work"}}, {"message": {"content": "3973"}},
                      {"done": True, "done_reason": "stop", "prompt_eval_count": 12,
                       "eval_count": 4, "eval_duration": 2_000_000_000,
                       "prompt_eval_duration": 1_000_000_000, "load_duration": 0}]
            self.wfile.write("\n".join(json.dumps(e) for e in events).encode() + b"\n")
        else:
            events = [{"choices": [{"delta": {"role": "assistant"}}]},
                      {"choices": [{"delta": {"reasoning_content": "work"}}]},
                      {"choices": [{"delta": {"content": "3973"}}]}]
            if self.mode != "truncated":
                events.append({"choices": [{"delta": {}, "finish_reason": "stop"}]})
                if self.mode == "lmstudio":
                    events[-1].update(usage={"prompt_tokens": 12, "completion_tokens": 4},
                                      stats={"tokens_per_second": 41.5, "time_to_first_token": 0.2, "stop_reason": "eosFound"})
                elif self.mode == "lmstudio_drafts":      # the last event LM Studio 0.4.30+2 streams while it drafts
                    events.append({"choices": [], "usage": {"prompt_tokens": 12, "completion_tokens": 4},
                                   "stats": {"total_draft_tokens_count": 6, "accepted_draft_tokens_count": 3,
                                             "rejected_draft_tokens_count": 3}})
                elif self.mode == "llama_server_drafts":
                    events[-1].update(usage={"prompt_tokens": 12, "completion_tokens": 4},
                                      timings={"predicted_n": 4, "predicted_ms": 100.0, "draft_n": 6, "draft_n_accepted": 3})
                elif self.mode != "no_usage":
                    events.append({"choices": [], "usage": {"prompt_tokens": 12, "completion_tokens": 4}})
            for e in events:
                self.wfile.write(("data: " + json.dumps(e) + "\r\n\r\n").encode())
            if self.mode != "truncated":
                self.wfile.write(b"data: [DONE]\n\n")
        self.wfile.flush()
        self.close_connection = True


class ProtocolTests(unittest.TestCase):
    def setUp(self):
        self.handler = type("PerTestHandler", (Handler,), {})
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), self.handler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.config = dict(protocol="openai", endpoint=f"http://127.0.0.1:{self.server.server_port}/v1/chat/completions",
                           served_model="fixture", timeout_s=5, context_tokens=4096)

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()

    def generate(self):
        return HTTPAdapter(self.config).generate([{"role": "user", "content": "test"}], 16, 1, 0)

    def test_stream_usage_and_reasoning(self):
        result = self.generate()
        self.assertEqual(result["text"], "3973")
        self.assertEqual(result["completion_tokens"], 4)
        self.assertLessEqual(result["first_output_s"], result["first_visible_s"])
        self.assertIsNone(result["backend_decode_tps"])

    def test_greedy_sampling_sends_each_platform_its_neutral_penalties(self):
        self.handler.bodies = []
        self.assertEqual(adapters.sampling_fields("engine", "lmstudio", 0.7), {})
        for platform, protocol in (("lmstudio", "openai"), ("koboldcpp", "openai"), ("ollama", "ollama")):
            with self.subTest(platform=platform):
                self.handler.mode, self.config["protocol"] = protocol, protocol
                self.config["sampling"] = adapters.sampling_fields("greedy", platform, 0)
                self.assertEqual(self.generate()["text"], "3973")
                body = self.handler.bodies[-1]
                sent = body["options"] if protocol == "ollama" else body
                self.assertEqual({k: sent[k] for k in adapters.GREEDY_PENALTIES[platform]}, adapters.GREEDY_PENALTIES[platform])
                self.assertEqual((sent["seed"], sent["temperature"]), (1, 0))
        neutral = {"repeat_penalty": 1.0, "presence_penalty": 0.0, "frequency_penalty": 0.0}
        self.assertEqual(adapters.GREEDY_PENALTIES["ollama"], neutral)
        self.assertEqual(adapters.GREEDY_PENALTIES["lmstudio"], neutral)
        # KoboldCpp applies the largest of its three repeat-penalty names: every one is sent, so none can be set elsewhere.
        self.assertEqual(adapters.GREEDY_PENALTIES["koboldcpp"], {**neutral, "rep_pen": 1.0, "repetition_penalty": 1.0})
        self.assertEqual(adapters.sampling_fields("greedy", None, 0), {})      # a fixture: mode and temperature only
        for mode, platform, temperature, extra, message in (
                ("greedy", "lmstudio", 0.5, None, "temperature 0"), ("greedy", None, 0.5, None, "temperature 0"),
                ("greedy", "vllm", 0, None, "platforms"), ("nucleus", "lmstudio", 0, None, "sampling must be"),
                ("greedy", "koboldcpp", 0, {"repetition_penalty": 1.1}, "request_options may not set repetition_penalty")):
            with self.subTest(mode=mode, platform=platform, temperature=temperature), self.assertRaisesRegex(ValueError, message):
                adapters.sampling_fields(mode, platform, temperature, extra)

    def test_greedy_sampling_sends_llama_server_the_penalties_and_switches_dry_and_xtc_off(self):
        # The names llama-server reads, checked at llama.cpp 1579b0254527 and ik_llama.cpp 0af42f7cc83f, at the values they
        # are built with: a GGUF, a launch flag or llama.cpp's config.ini can change these defaults, a request overrides them.
        neutral = {"repeat_penalty": 1.0, "presence_penalty": 0.0, "frequency_penalty": 0.0, "dry_multiplier": 0.0,
                   "xtc_probability": 0.0}
        self.assertEqual(set(adapters.GREEDY_PENALTIES), {"ollama", "lmstudio", "koboldcpp", "llama.cpp", "ik_llama.cpp"})
        self.handler.bodies = []
        for platform in ("llama.cpp", "ik_llama.cpp"):
            with self.subTest(platform=platform):
                self.assertEqual(adapters.GREEDY_PENALTIES[platform], neutral)
                self.config["sampling"] = adapters.sampling_fields("greedy", platform, 0)
                self.assertEqual(self.generate()["text"], "3973")
                body = self.handler.bodies[-1]
                self.assertEqual({k: body[k] for k in neutral}, neutral)
                self.assertEqual((body["seed"], body["temperature"], body["max_tokens"]), (1, 0, 16))
                for extra in ({"repeat_penalty": 1.1}, {"repetition_penalty": 1.1},      # an alias of repeat_penalty there
                              {"dry_multiplier": 0.8}, {"xtc_probability": 0.5, "xtc_threshold": 0.1}):
                    with self.assertRaisesRegex(ValueError, "request_options may not set " + next(iter(extra))):
                        adapters.sampling_fields("greedy", platform, 0, extra)
                with self.assertRaisesRegex(ValueError, "temperature 0"):
                    adapters.sampling_fields("greedy", platform, 0.2)
        self.assertEqual(adapters.sampling_fields("engine", "llama.cpp", 0.7), {})

    def test_sampling_fields_never_override_controlled_fields_or_request_options(self):
        for protocol, sampling, extra in (("ollama", {"seed": 2}, {}), ("openai", {"max_tokens": 9}, {}),
                                          ("openai", {"repeat_penalty": 1.0}, {"repeat_penalty": 1.3}),
                                          ("openai", {"rep_pen": 1.0}, {"repetition_penalty": 1.3})):
            with self.subTest(protocol=protocol, sampling=sampling), self.assertRaisesRegex(ValueError, "sampling cannot override"):
                HTTPAdapter(dict(self.config, protocol=protocol, sampling=sampling, request_options=extra)).generate(
                    [{"role": "user", "content": "test"}], 16, 1, 0)

    def test_missing_usage_is_unknown_not_chunk_count(self):
        self.handler.mode = "no_usage"
        result = self.generate()
        self.assertIsNone(result["completion_tokens"])
        self.assertIsNone(result["output_tokens_per_wall_second"])

    def test_ollama_backend_timing(self):
        self.handler.mode = "ollama"
        self.config["protocol"] = "ollama"
        result = self.generate()
        self.assertEqual(result["backend_decode_tps"], 2)
        self.assertEqual(result["backend_prefill_tps"], 12)

    def test_lmstudio_stats_report_explicit_decode_rate(self):
        self.handler.mode = "lmstudio"
        result = self.generate()
        self.assertEqual(result["completion_tokens"], 4)
        self.assertEqual(result["backend_decode_tps"], 41.5)
        self.assertIsNone(result["backend_prefill_tps"])
        self.assertEqual(result["finish_reason"], "stop")

    def test_only_disabled_means_no_drafts_and_look_alikes_are_refused(self):
        self.assertTrue(adapters.drafts_off({"speculative_decoding": "disabled"}))
        for used in ("draft-mtp, LM Studio default", "record_actual_MTP_setting", "not read; server default"):
            self.assertFalse(adapters.drafts_off({"speculative_decoding": used}))
        self.assertEqual((adapters.drafts_off({}), adapters.drafts_off({}, missing=True)), (False, True))
        # each reads like "off" in a record, while a server would draft
        for value in (None, False, 0, "", " ", "off", "OFF", "none", "No", "false", "Disabled", "disabled ", "disable"):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "speculative_decoding must be `disabled` or describe"):
                adapters.drafts_off({"speculative_decoding": value})
            with self.subTest(value=value, adapter=True), self.assertRaisesRegex(ValueError, "speculative_decoding"):
                HTTPAdapter(dict(self.config, speculative_decoding=value))

    def test_speculation_recorded_as_disabled_is_switched_off_in_ollama(self):
        """A library package can carry a draft model, or use the model's MTP head; `draft_num_predict` 0 runs it without."""
        self.handler.bodies, self.handler.mode, self.config["protocol"] = [], "ollama", "ollama"
        for setting, sent in (("disabled", 0), ("draft-mtp, package default", None), (None, None)):
            with self.subTest(setting=setting):
                self.config.pop("speculative_decoding", None)
                if setting is not None:
                    self.config["speculative_decoding"] = setting
                self.assertEqual(self.generate()["text"], "3973")
                options = self.handler.bodies[-1]["options"]
                self.assertEqual(options.get("draft_num_predict"), sent)
                # Ollama loads the model again when one of these differs from the request that loaded it
                load = adapters.ollama_load_options(self.config)
                self.assertEqual({k: options.get(k) for k in ("num_ctx", "draft_num_predict")}, {"draft_num_predict": None, **load})
        self.handler.mode, self.config["protocol"] = "openai", "openai"
        self.config["speculative_decoding"] = "disabled"
        self.generate()
        self.assertNotIn("draft_num_predict", self.handler.bodies[-1])      # an Ollama option; other servers get none

    def test_a_reply_with_drafts_fails_a_run_that_records_none(self):
        for mode in ("lmstudio_drafts", "llama_server_drafts"):
            with self.subTest(mode=mode):
                self.handler.mode = mode
                self.config["speculative_decoding"] = "disabled"
                with self.assertRaisesRegex(adapters.DraftsReported, "speculative_decoding"):
                    self.generate()
                self.config["speculative_decoding"] = "draft-mtp, server default"      # recorded as used
                self.assertEqual(self.generate()["completion_tokens"], 4)
                del self.config["speculative_decoding"]      # no statement to contradict
                self.assertEqual(self.generate()["completion_tokens"], 4)
        self.handler.mode, self.config["speculative_decoding"] = "lmstudio", "disabled"
        self.assertEqual(self.generate()["completion_tokens"], 4)      # no drafts reported

    def test_truncation_is_failure(self):
        self.handler.mode = "truncated"
        with self.assertRaises(RuntimeError):
            self.generate()

    def test_redirect_rejected(self):
        self.handler.mode = "redirect"
        with self.assertRaisesRegex(RuntimeError, "302"):
            self.generate()

    def test_wall_clock_deadline(self):
        self.handler.mode = "slow"
        self.config["timeout_s"] = .05
        with self.assertRaises(TimeoutError):
            self.generate()

    def test_slow_first_byte_is_bounded_by_request_deadline_not_connect_timeout(self):
        # Ollama loads the model on the first request; a 30 GiB load kept the socket silent for 30 s.
        self.handler.mode = "late"
        with mock.patch.object(adapters, 'CONNECT_TIMEOUT_S', .1):
            result = self.generate()
        self.assertEqual(result["finish_reason"], "stop")

    def test_endpoint_scope(self):
        for url in ["https://example.com/", "http://192.168.1.1/", "http://localhost/", "http://user:pw@127.0.0.1/", "file:///tmp/a", "http://127.0.0.1/?key=x"]:
            with self.subTest(url=url), self.assertRaises(ValueError):
                endpoint_parts(url)
        self.assertEqual(endpoint_parts("http://[::1]:8000/v1").hostname, "::1")

    def test_endpoint_has_one_spelling(self):
        # urlsplit forgives every one of these, and each used to pass as a loopback endpoint.
        for url in [" http://127.0.0.1:8000/v1", "http://127.0.0.1:8000/v1\n", "ht\ttp://127.0.0.1:8000/v1",
                    "http://127.0.0.1:8000/v1 x", "HTTP://127.0.0.1:8000/v1",
                    "http://127.0.0.1:99999/v1", "http://127.0.0.1:0/v1", "http://127.0.0.1:/v1", "http://127.0.0.1:080/v1",
                    "http://[::ffff:127.0.0.1]:8000/v1", "http://[::1%25eth0]:8000/v1", "http://[0:0:0:0:0:0:0:1]:8000/v1",
                    b"http://127.0.0.1:8000/v1", None]:
            with self.subTest(url=url), self.assertRaises(ValueError):
                endpoint_parts(url)
        for url, port in [("http://127.0.0.1/v1", None), ("http://127.0.0.1:8000/v1", 8000), ("http://127.0.0.2:65535", 65535),
                          ("http://[::1]/v1", None), ("http://[::1]:8000/v1", 8000)]:
            with self.subTest(url=url):
                self.assertEqual(endpoint_parts(url).port, port)
