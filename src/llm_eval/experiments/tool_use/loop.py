"""One trial: model turns, simulated tool results and the limits that end it."""
import http.client
import json
import math
import re
import time

from llm_eval.adapters import DraftsReported, IncompleteStream
from llm_eval.experiments.tool_use import tools, workload

MAX_CALLS_PER_TURN = 8
MAX_ERRORED_CALLS = 3
TOKEN_SAFETY = 1.5        # model tokens per whitespace token, as in the other context guards
BYTES_PER_TOKEN = 3       # the byte bound of the same guard
TURN_FIELDS = ('finish_reason', 'reasoning_chars', 'elapsed_s', 'first_output_s', 'first_visible_s',
               'first_call_s', 'prompt_tokens', 'completion_tokens', 'token_count_source',
               'output_tokens_per_wall_second', 'backend_decode_tps', 'backend_prefill_tps', 'backend_load_s')


def context_need(messages, definitions, max_tokens):
    text = json.dumps([messages, definitions], ensure_ascii=False)
    estimate = max(math.ceil(TOKEN_SAFETY * len(text.split())),
                   math.ceil(len(text.encode('utf-8')) / BYTES_PER_TOKEN))
    return estimate + max_tokens


def echo(protocol, text, calls):
    """The assistant turn and tool results as the next request carries them; reasoning is dropped."""
    results = [json.dumps(call['result'], ensure_ascii=False) for call in calls]
    if protocol == 'ollama':
        assistant = {'role': 'assistant', 'content': text, 'tool_calls': [{'function': {
            'name': call['name'],
            'arguments': call['arguments'] if isinstance(call['arguments'], dict) else {}}} for call in calls]}
        return [assistant] + [{'role': 'tool', 'tool_name': call['name'], 'content': result}
                              for call, result in zip(calls, results)]
    sent = []
    for call in calls:
        raw = call.get('arguments_raw')
        if not isinstance(call['arguments'], dict):
            raw = '{}'
        elif not isinstance(raw, str) or not raw.strip():
            raw = json.dumps(call['arguments'], ensure_ascii=False)
        sent.append({'id': call['id'], 'type': 'function', 'function': {'name': call['name'], 'arguments': raw}})
    assistant = {'role': 'assistant', 'content': text or '', 'tool_calls': sent}
    return [assistant] + [{'role': 'tool', 'tool_call_id': call['id'], 'content': result}
                          for call, result in zip(calls, results)]


def _execute(world, task, call, number):
    if number >= MAX_CALLS_PER_TURN:
        return {'error': 'too_many_calls'}, False
    if call['decode_error']:
        return {'error': 'invalid_arguments', 'problems': ['arguments are not a JSON object']}, False
    if call['name'] not in task['tools']:
        return {'error': 'unknown_tool'}, False
    result = world.call(call['name'], call['arguments'])
    return result, world.last_fault


def _transport_code(error):
    if isinstance(error, IncompleteStream):
        return 'incomplete_stream'
    status = re.search(r'HTTP status (\d{3})', str(error))
    return 'request_rejected' if status and status[1].startswith('4') else 'server_error'


def run_trial(task, gold, client, *, system_prompt, max_tokens, seed, temperature, context_tokens,
              trial_timeout_s, request_timeout_s=None, clock=time.perf_counter):
    world = workload.world(task)
    definitions = tools.definitions(task['tools'], task.get('variant'))
    messages = [{'role': 'system', 'content': system_prompt}, {'role': 'user', 'content': task['message']}]
    followups = list(task.get('followups', ()))
    turn_limit = 2 * len(gold['turns']) + 2
    turns, errored = [], 0
    loop_code = transport = None
    start = clock()
    while loop_code is None and transport is None:
        remaining = trial_timeout_s - (clock() - start)
        if len(turns) >= turn_limit:
            loop_code = 'turn_limit'
            break
        if remaining <= 0:
            loop_code = 'time_limit'
            break
        if context_need(messages, definitions, max_tokens) > context_tokens:
            loop_code = 'context_exhausted'
            break
        allowed = min(remaining, request_timeout_s) if request_timeout_s else remaining
        try:
            reply = client.chat(messages, definitions, max_tokens, seed, temperature, timeout_s=allowed)
        except DraftsReported:
            raise
        except TimeoutError:
            if request_timeout_s and allowed < request_timeout_s:
                loop_code = 'time_limit'
            else:
                transport = 'timeout'
            break
        except (RuntimeError, OSError, ValueError, http.client.HTTPException) as error:
            transport = _transport_code(error)
            break
        calls = []
        for number, call in enumerate(reply['calls']):
            call = {**call, 'id': call['id'] or f'call_{len(turns)}_{number}'}
            call['result'], call['faulted'] = _execute(world, task, call, number)
            errored = errored + 1 if 'error' in call['result'] else 0
            calls.append(call)
        turn = {key: reply[key] for key in TURN_FIELDS}
        turn.update(calls=calls, text=reply['text'], followup=False)
        turns.append(turn)
        if calls:
            messages += echo(client.protocol, reply['text'], calls)
            if errored >= MAX_ERRORED_CALLS:
                loop_code = 'tool_error_limit'
        elif reply['finish_reason'] == 'length' and not reply['text'].strip():
            loop_code = 'output_cap_reached'
        else:
            messages.append({'role': 'assistant', 'content': reply['text']})
            if not followups:
                break
            turn['followup'] = True
            messages.append({'role': 'user', 'content': followups.pop(0)})
    return {'turns': turns, 'transport': transport, 'loop': loop_code, 'state': world.state,
            'messages': messages}


def _reply(text='', calls=()):
    """A reply without a server: the same fields, with no time or token measurement."""
    reply = dict.fromkeys(TURN_FIELDS)
    reply.update(finish_reason='tool_calls' if calls else 'stop', reasoning_chars=0,
                 token_count_source='unavailable', text=text, calls=[
                     {'id': '', 'name': call['name'], 'arguments': call['arguments'],
                      'arguments_raw': json.dumps(call['arguments'], ensure_ascii=False),
                      'decode_error': None} for call in calls])
    return reply


class ReplayClient:
    """Plays scripted turns; used by the fixture mode."""

    protocol = 'openai'

    def __init__(self, turns):
        self._turns = list(turns)
        self._used = 0

    def chat(self, messages, definitions, max_tokens, seed, temperature, timeout_s=None):
        turn = self._turns[self._used] if self._used < len(self._turns) else {}
        self._used += 1
        return _reply(turn.get('answer', ''), turn.get('calls', ()))


class NeverCallClient(ReplayClient):
    """Baseline: never calls a tool and answers nothing."""

    def __init__(self):
        super().__init__(())


class FirstToolClient(ReplayClient):
    """Baseline: calls the first offered tool with no arguments, then answers nothing."""

    def __init__(self):
        super().__init__(())

    def chat(self, messages, definitions, max_tokens, seed, temperature, timeout_s=None):
        if messages[-1]['role'] == 'tool':
            return _reply()
        return _reply(calls=[{'name': definitions[0]['function']['name'], 'arguments': {}}])
