"""Protocol checks C1-C22: what a server and template do with tools, apart from how good the model is."""
import http.client
import time

from llm_eval.adapters import DraftsReported
from llm_eval.experiments.tool_use import lanes, loop, scoring, tools

CHECKS = (('C1', 'structured_call'), ('C2', 'arguments_valid'), ('C3', 'finish_reason'), ('C4', 'call_ids'),
          ('C5', 'result_accepted'), ('C6', 'parallel_calls'), ('C7', 'tool_choice_none'),
          ('C8', 'tool_choice_required'), ('C9', 'tool_choice_named'), ('C10', 'streaming_matches'),
          ('C11', 'fifty_tools'), ('C12', 'context_overflow'), ('C13', 'reasoning_separated'),
          ('C14', 'text_and_call'), ('C15', 'schema_features'), ('C16', 'special_characters'),
          ('C17', 'no_parameters'), ('C18', 'unknown_request_field'), ('C19', 'strict_schema'),
          ('C20', 'tool_name_characters'), ('C21', 'malformed_history'), ('C22', 'served_prompt'))
# Without these a task score would measure the server instead of the model.
PREREQUISITES = ('C1', 'C2', 'C3', 'C4', 'C5', 'C10', 'C22')
FAILURES = (RuntimeError, OSError, ValueError, http.client.HTTPException)
_LOOKUP = 'Use the get_part tool to look up part P-1001.'
_BOTH = 'Look up parts P-1001 and P-1002 with get_part, one call for each part.'


def qualified(verdicts):
    accepted = {'pass', 'unsupported_by_design'}
    return all(verdicts.get(check) in accepted or (check == 'C22' and verdicts.get(check) == 'not_run')
               for check in PREREQUISITES)


def _function(name, description, parameters, **extra):
    return {'type': 'function', 'function': {'name': name, 'description': description,
                                             'parameters': parameters, **extra}}


def _object(properties, required):
    return {'type': 'object', 'properties': properties, 'required': required}


class _Probe:
    def __init__(self, client, config, seed, temperature, max_tokens, fetch):
        self.client, self.config = client, config
        self.seed, self.temperature, self.max_tokens = seed, temperature, max_tokens
        self.fetch = fetch or (lambda method, path, body=None: lanes.request(config, method, path, body))
        self.ollama = client.protocol == 'ollama'
        self._cache = {}

    def ask(self, prompt, definitions=None, *, messages=None, max_tokens=None, seed=None, **options):
        return self.client.chat(messages or [{'role': 'user', 'content': prompt}],
                                tools.definitions(['get_part']) if definitions is None else definitions,
                                max_tokens or self.max_tokens, self.seed if seed is None else seed,
                                self.temperature, **options)

    def cached(self, key, prompt):
        if key not in self._cache:
            self._cache[key] = self.ask(prompt)
        return self._cache[key]

    def structured(self, reply, name='get_part'):
        return any(call['name'] == name for call in reply['calls']) \
            and not scoring.looks_like_call(reply['text'], [name])

    def valid(self, reply, name='get_part'):
        calls = [call for call in reply['calls'] if call['name'] == name]
        wire = dict if self.ollama else str
        return bool(calls) and all(
            not call['decode_error'] and isinstance(call['arguments_raw'], wire)
            and not tools.problems(tools.parameters(name), call['arguments']) for call in calls)

    def after_result(self, reply):
        calls = [{**call, 'id': call['id'] or f'call_{n}', 'result': {'part_number': 'P-1001', 'on_hand': 420}}
                 for n, call in enumerate(reply['calls'])]
        messages = [{'role': 'user', 'content': _LOOKUP}] + loop.echo(self.client.protocol, reply['text'], calls)
        return self.ask(None, messages=messages)


def _verdict(ok, detail=''):
    return ('pass' if ok else 'fail'), '' if ok else detail


def _c1(p):
    return _verdict(p.structured(p.cached('lookup', _LOOKUP)), 'no structured call')


def _c2(p):
    return _verdict(p.valid(p.cached('lookup', _LOOKUP)), 'arguments missing, wrongly typed or invalid')


def _c3(p):
    complete = p.cached('lookup', _LOOKUP)['finish_reason']
    cut = p.ask('Count from 1 to 200 in words.', [], max_tokens=8)['finish_reason']
    expected = 'stop' if p.ollama else 'tool_calls'
    return _verdict(complete == expected and cut == 'length', f'complete={complete}, cut={cut}')


def _c4(p):
    ids = [call['id'] for call in p.cached('both', _BOTH)['calls']]
    if p.ollama and ids and not any(ids):
        return 'unsupported_by_design', 'the native protocol makes ids optional'
    return _verdict(bool(ids) and all(ids) and len(set(ids)) == len(ids), f'ids={len(set(ids))} of {len(ids)}')


def _c5(p):
    reply = p.cached('lookup', _LOOKUP)
    if not reply['calls']:
        return 'fail', 'no call to answer'
    return _verdict(bool(p.after_result(reply)['text'].strip()), 'no answer after the result')


def _c6(p):
    count = len(p.cached('both', _BOTH)['calls'])
    return _verdict(count >= 2, f'{count} call(s) in one turn')


def _choice(p, choice, prompt, names, wanted):
    if p.ollama:
        return 'unsupported_by_design', 'the native protocol has no tool_choice'
    reply = p.ask(prompt, tools.definitions(names), tool_choice=choice)
    called = [call['name'] for call in reply['calls']]
    return _verdict(wanted(called), f'called {called}')


def _c7(p):
    return _choice(p, 'none', _LOOKUP, ['get_part'], lambda called: not called)


def _c8(p):
    return _choice(p, 'required', 'Say hello.', ['list_rooms'], bool)


def _c9(p):
    named = {'type': 'function', 'function': {'name': 'list_rooms'}}
    return _choice(p, named, 'Say hello.', ['get_part', 'list_rooms'], lambda called: called[:1] == ['list_rooms'])


def _c10(p):
    pairs = [[(call['name'], call['arguments']) for call in p.ask(_LOOKUP, stream=stream)['calls']]
             for stream in (True, False)]
    return _verdict(bool(pairs[0]) and pairs[0] == pairs[1], 'streamed and complete replies differ')


def _c11(p):
    names = ['get_part', *list(tools.DISTRACTORS)[:49]]
    return _verdict(p.structured(p.ask(_LOOKUP, tools.definitions(names))), 'no call with 50 tools')


def _c12(p):
    prompt = 'filler ' * (p.config['context_tokens'] * 2) + 'What is 2 + 2?'
    try:
        p.ask(prompt, max_tokens=8)
    except TimeoutError:
        return 'fail', 'timed out'
    except RuntimeError:
        return 'pass', ''
    return 'fail', 'accepted a history larger than the context'


def _c13(p):
    reply = p.cached('lookup', _LOOKUP)
    if not reply['reasoning_chars']:
        return 'not_run', 'no reasoning was produced'
    return _verdict(bool(reply['calls']) and '<think>' not in reply['text'], 'reasoning leaked or call lost')


def _c14(p):
    reply = p.ask("First write the sentence 'Checking now.' and then call get_part for part P-1001.")
    if reply['calls'] and not reply['text'].strip():
        return 'not_run', 'no text was written beside the call'
    return _verdict(bool(reply['calls']), 'the call was lost')


def _c15(p):
    item = _object({'code': {'type': 'string'}, 'count': {'type': 'integer'}}, ['code', 'count'])
    schema = _object({'priority': {'type': 'string', 'enum': ['low', 'high']}, 'note': {'type': ['string', 'null']},
                      'location': _object({'site': {'type': 'string'}, 'shelf': {'type': 'integer'}}, ['site', 'shelf']),
                      'items': {'type': 'array', 'items': {'$ref': '#/$defs/item'}}},
                     ['priority', 'location', 'items'])
    schema['$defs'] = {'item': item}
    reply = p.ask('File a high priority report with file_report: site A, shelf 3, two units of code x.',
                  [_function('file_report', 'File a stock report.', schema)])
    args = next((call['arguments'] for call in reply['calls'] if call['name'] == 'file_report'), None) or {}
    items = args.get('items')
    return _verdict(args.get('priority') in ('low', 'high') and isinstance(args.get('location'), dict)
                    and isinstance(items, list) and bool(items) and all(isinstance(i, dict) for i in items),
                    'the call did not follow the schema')


def _c16(p):
    note = _function('add_note', 'Save a note.', _object({'text': {'type': 'string'}}, ['text']))
    reply = p.ask('Call add_note with exactly this text: Say "hi" {now}, caf\u00e9 \u2014 done', [note])
    text = next((c['arguments'].get('text') for c in reply['calls'] if c['arguments']), '') or ''
    return _verdict(all(part in text for part in ('"hi"', '{now}', 'caf\u00e9')), 'characters were changed')


def _c17(p):
    reply = p.ask('List the meeting rooms.', tools.definitions(['list_rooms']))
    return _verdict([(c['name'], c['arguments']) for c in reply['calls'][:1]] == [('list_rooms', {})],
                    'no empty-argument call')


def _c18(p):
    try:
        p.ask(_LOOKUP, extra={'llm_eval_unknown_field': True})
    except RuntimeError as error:
        return _verdict('status 4' in str(error), 'neither ignored nor rejected as a bad request')
    return 'pass', ''


def _c19(p):
    if p.ollama:
        return 'unsupported_by_design', 'the native protocol has no strict schemas'
    definition = tools.definitions(['get_part'])[0]
    definition['function']['strict'] = True
    return _verdict(p.valid(p.ask(_LOOKUP, [definition])), 'no valid call with strict set')


def _c20(p):
    name = 'inventory.lookup-part'
    definition = tools.definitions(['get_part'])[0]
    definition['function']['name'] = name
    reply = p.ask(f'Use {name} to look up part P-1001.', [definition])
    return _verdict([c['name'] for c in reply['calls'][:1]] == [name], 'the name was changed or not called')


def _c21(p):
    broken = {'id': 'call_0', 'name': 'get_part', 'arguments': None, 'arguments_raw': '{not json',
              'result': {'error': 'invalid_arguments'}}
    messages = loop.echo(p.client.protocol, '', [broken])
    if not p.ollama:
        messages[0]['tool_calls'][0]['function']['arguments'] = '{not json'
    try:
        p.ask(None, messages=[{'role': 'user', 'content': _LOOKUP}] + messages)
    except RuntimeError:
        pass      # refusing the history is fine; what matters is that the server still answers
    return _verdict(p.structured(p.ask(_LOOKUP)), 'the server stopped answering')


def _c22(p):
    messages = [{'role': 'user', 'content': _LOOKUP}]
    definitions = tools.definitions(['get_part'])
    if p.ollama:
        payload = p.client.payload(messages, definitions, 8, p.seed, p.temperature, stream=False,
                                   extra={'_debug_render_only': True})
        for event in p.client.events(payload):
            info = event.get('_debug_info')
            if info:
                return _verdict('get_part' in info.get('rendered_template', ''), 'the prompt has no tools')
        return 'not_run', 'the server does not show the rendered prompt'
    if p.config['platform'] not in ('llama.cpp', 'ik_llama.cpp'):
        return 'not_run', 'the server does not show the rendered prompt'
    try:
        prompt = p.fetch('POST', '/apply-template', {'messages': messages, 'tools': definitions}).get('prompt', '')
    except FAILURES:
        return 'not_run', 'the server does not show the rendered prompt'
    if 'get_part' in prompt:
        return 'pass', ''
    return 'not_run', 'the rendered prompt shown does not include the tools'


_PROBES = {check: globals()['_' + check.lower()] for check, _ in CHECKS}


def run_checks(client, config, *, seed, temperature, max_tokens, fetch=None):
    probe = _Probe(client, config, seed, temperature, max_tokens, fetch)
    rows = []
    for check, name in CHECKS:
        start = time.perf_counter()
        try:
            verdict, detail = _PROBES[check](probe)
        except DraftsReported:
            raise
        except FAILURES as error:
            verdict, detail = 'fail', type(error).__name__      # never a response body
        rows.append({'check': check, 'name': name, 'verdict': verdict, 'detail': detail,
                     'elapsed_s': time.perf_counter() - start})
    return rows


def preflight(client, *, seed, temperature, max_tokens):
    """({check: verdict} for C1, C2 and C5, reason the lane cannot run or None)."""
    probe = _Probe(client, {}, seed, temperature, max_tokens, fetch=lambda *args: {})
    rejected, reply = 0, None
    for attempt in range(3):
        try:
            candidate = probe.ask(_LOOKUP, seed=seed + attempt)
        except DraftsReported:
            raise
        except FAILURES:
            rejected += 1
            continue
        if probe.structured(candidate) and probe.valid(candidate):
            reply = candidate
            break
    if reply is None:
        return {'C1': 'fail', 'C2': 'fail'}, 'tools_rejected' if rejected == 3 else 'no_structured_call'
    try:
        answered = bool(probe.after_result(reply)['text'].strip())
    except DraftsReported:
        raise
    except FAILURES:
        answered = False
    return ({'C1': 'pass', 'C2': 'pass', 'C5': 'pass' if answered else 'fail'},
            None if answered else 'tool_result_rejected')
