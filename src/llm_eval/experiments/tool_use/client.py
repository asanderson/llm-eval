"""One chat request with tools, streamed or not, for both wire protocols.

Text, reasoning, timing and token fields match `adapters.HTTPAdapter`; this
client also joins streamed tool calls and decodes their arguments.
"""
import json
import time

from llm_eval.adapters import (DraftsReported, IncompleteStream, PENALTY_FIELDS, configured_endpoint,
                               drafts_off, ollama_load_options, positive_count, request_events)

MAX_ARGUMENT_BYTES = 4096
# The request fields the measurement owns. Anything here would change what is measured.
REFUSED_OPTIONS = frozenset({
    'model', 'messages', 'stream', 'options', 'seed', 'temperature', 'max_tokens', 'max_completion_tokens',
    'stream_options', 'tools', 'tool_choice', 'functions', 'function_call', 'parallel_tool_calls',
    'truncate', 'shift', 'response_format', 'format', 'grammar', 'json_schema'})


def refused_options(request_options):
    return sorted(REFUSED_OPTIONS & set(request_options or {}))


def _no_duplicates(pairs):
    if len({key for key, _ in pairs}) != len(pairs):
        raise ValueError('duplicate key')
    return dict(pairs)


def _refuse(value):
    raise ValueError(f'{value} is not JSON')


def decode_arguments(raw, finish_reason=None):
    """(arguments, None) or (None, reason code). An Ollama server sends an object already."""
    if isinstance(raw, dict):
        return raw, None
    failed = None, 'truncated_call' if finish_reason == 'length' else 'undecodable_arguments'
    if not isinstance(raw, str) or len(raw.encode('utf-8')) > MAX_ARGUMENT_BYTES:
        return failed
    if not raw.strip():
        return {}, None
    try:
        value = json.loads(raw, object_pairs_hook=_no_duplicates, parse_constant=_refuse)
    except (ValueError, RecursionError):
        return failed
    return (value, None) if isinstance(value, dict) else failed


class _Calls:
    """Tool calls assembled from complete entries (Ollama) or indexed fragments (OpenAI)."""

    def __init__(self):
        self.entries = []
        self._by_index = {}

    def add(self, item):
        function = item.get('function') or {}
        index = item.get('index')
        if index is None:
            fresh = not self.entries or (item.get('id') and item['id'] != self.entries[-1]['id'])
            index = len(self.entries) if fresh else len(self.entries) - 1
        if index not in self._by_index:
            self._by_index[index] = len(self.entries)
            self.entries.append({'id': '', 'name': '', 'raw': None})
        entry = self.entries[self._by_index[index]]
        entry['id'] = entry['id'] or item.get('id') or ''
        entry['name'] = entry['name'] or function.get('name') or ''
        arguments = function.get('arguments')
        if isinstance(arguments, str) and (entry['raw'] is None or isinstance(entry['raw'], str)):
            entry['raw'] = (entry['raw'] or '') + arguments
        elif arguments is not None:
            entry['raw'] = arguments

    def finished(self, finish_reason):
        out = []
        for entry in self.entries:
            raw = '' if entry['raw'] is None else entry['raw']
            arguments, error = decode_arguments(raw, finish_reason)
            out.append({'id': entry['id'], 'name': entry['name'], 'arguments': arguments,
                        'arguments_raw': raw, 'decode_error': error})
        return out


class ChatClient:
    def __init__(self, config):
        self.config = config
        self.protocol = config['protocol']
        self.no_drafts = drafts_off(config)
        configured_endpoint(config['endpoint'], config.get('network'))

    def payload(self, messages, tools, max_tokens, seed, temperature, *, stream=True, tool_choice='auto',
                extra=None):
        """The request body; `extra` adds the fields a protocol probe tests."""
        return {**self._payload(messages, tools, max_tokens, seed, temperature, stream, tool_choice), **(extra or {})}

    def _payload(self, messages, tools, max_tokens, seed, temperature, stream, tool_choice):
        c = self.config
        extra = c.get('request_options', {})
        refused = refused_options(extra)
        if refused:
            raise ValueError(f'request_options cannot override benchmark-controlled fields: {refused}')
        sampling = c.get('sampling', {})
        if sampling and PENALTY_FIELDS & set(extra):
            raise ValueError('a penalty or sampler field is set twice')
        base = {'model': c['served_model'], 'messages': messages, 'stream': stream}
        if tools:
            base['tools'] = tools
        if self.protocol == 'ollama':
            options = {'num_predict': max_tokens, **ollama_load_options(c), 'seed': seed,
                       'temperature': temperature}
            if set(sampling) & set(options):
                raise ValueError('sampling cannot override benchmark-controlled fields')
            # Never let the server drop or shift the history to make a long trial fit.
            return {**base, 'options': {**options, **sampling}, 'truncate': False, 'shift': False, **extra}
        payload = {**base, 'max_tokens': max_tokens, 'seed': seed, 'temperature': temperature, **extra}
        if tools:
            payload.update(tool_choice=tool_choice, parallel_tool_calls=True)
        if set(sampling) & (set(payload) | {'stream_options'}):
            raise ValueError('sampling cannot override benchmark-controlled fields')
        payload.update(sampling)
        if stream and c.get('request_usage', True):
            payload['stream_options'] = {'include_usage': True}
        return payload

    def events(self, payload, timeout_s=None):
        c = self.config
        protocol = self.protocol if payload.get('stream') else 'json'
        return request_events(c['endpoint'], payload, protocol, timeout_s or c['timeout_s'],
                              c.get('api_key_env'), c.get('network'),
                              connect_timeout_s=c.get('connect_timeout_s'))

    def chat(self, messages, tools, max_tokens, seed, temperature, timeout_s=None, **kwargs):
        payload = self.payload(messages, tools, max_tokens, seed, temperature, **kwargs)
        start = time.perf_counter()
        first = first_visible = first_call = None
        content, reasoning = [], []
        calls = _Calls()
        input_tokens = output_tokens = drafts = finish_reason = None
        decode_tps = prefill_tps = load_s = None
        done = False
        for event in self.events(payload, timeout_s):
            if event.get('error'):
                raise RuntimeError('Backend reported an error (body omitted)')
            now = time.perf_counter()
            if self.protocol == 'ollama':
                delta = event.get('message') or {}
                visible = delta.get('content') or ''
                hidden = delta.get('thinking') or ''
                if event.get('done') or not payload['stream']:
                    done = True
                    finish_reason = event.get('done_reason')
                    input_tokens = positive_count(event.get('prompt_eval_count'))
                    output_tokens = positive_count(event.get('eval_count'))
                    if event.get('eval_duration', 0) > 0 and output_tokens is not None:
                        decode_tps = output_tokens * 1e9 / event['eval_duration']
                    if event.get('prompt_eval_duration', 0) > 0 and input_tokens is not None:
                        prefill_tps = input_tokens * 1e9 / event['prompt_eval_duration']
                    if event.get('load_duration') is not None:
                        load_s = event['load_duration'] / 1e9
            else:
                choices = event.get('choices') or []
                choice = choices[0] if choices else {}
                delta = choice.get('delta') or choice.get('message') or {}
                visible = delta.get('content') or ''
                hidden = delta.get('reasoning_content', delta.get('reasoning', '')) or ''
                finish_reason = choice.get('finish_reason') or finish_reason
                done = done or event.get('_done', False) or finish_reason is not None
                usage = event.get('usage') or {}
                if usage.get('prompt_tokens') is not None:
                    input_tokens = positive_count(usage['prompt_tokens'])
                if usage.get('completion_tokens') is not None:
                    output_tokens = positive_count(usage['completion_tokens'])
                timings = event.get('timings') or {}
                if timings.get('predicted_ms', 0) > 0:
                    decode_tps = timings['predicted_n'] * 1000 / timings['predicted_ms']
                if timings.get('prompt_ms', 0) > 0:
                    prefill_tps = timings['prompt_n'] * 1000 / timings['prompt_ms']
                stats = event.get('stats') if isinstance(event.get('stats'), dict) else {}
                rate = stats.get('tokens_per_second')
                drafts = stats.get('total_draft_tokens_count') or timings.get('draft_n') or drafts
                if isinstance(rate, (int, float)) and not isinstance(rate, bool) and rate > 0:
                    decode_tps = float(rate)
            if not isinstance(visible, str) or not isinstance(hidden, str):
                raise ValueError('Only text deltas are supported')
            entries = delta.get('tool_calls') or []
            for item in entries:
                calls.add(item if self.protocol != 'ollama' else {**item, 'index': len(calls.entries)})
            if entries and first_call is None:
                first_call = now - start
            if (visible or hidden or entries) and first is None:
                first = now - start
            if visible and first_visible is None:
                first_visible = now - start
            content.append(visible)
            reasoning.append(hidden)
        if not done:
            raise IncompleteStream('Incomplete stream: no completion marker or finish reason')
        if self.no_drafts and drafts:
            raise DraftsReported('The server used speculative decoding, but the run config records '
                                 'speculative_decoding as disabled')
        elapsed = time.perf_counter() - start
        return {'text': ''.join(content), 'reasoning_chars': sum(map(len, reasoning)),
                'elapsed_s': elapsed, 'first_output_s': first, 'first_visible_s': first_visible,
                'prompt_tokens': input_tokens, 'completion_tokens': output_tokens,
                'token_count_source': 'backend_usage' if output_tokens is not None else 'unavailable',
                'output_tokens_per_wall_second': output_tokens / elapsed if output_tokens is not None else None,
                'backend_decode_tps': decode_tps, 'backend_prefill_tps': prefill_tps,
                'backend_load_s': load_s, 'finish_reason': finish_reason,
                'calls': calls.finished(finish_reason), 'first_call_s': first_call}
