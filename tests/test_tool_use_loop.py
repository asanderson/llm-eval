"""The chat client with tools and the trial loop, without any model."""
import json
import unittest
from pathlib import Path
from unittest import mock

from llm_eval import adapters
from llm_eval.experiments.tool_use import client, loop, scoring, tools, workload

SUITE = Path(__file__).resolve().parents[1] / 'experiments/tool-use/workloads/original-v1.json'

OPENAI = {'platform': 'llama.cpp', 'protocol': 'openai', 'served_model': 'm', 'timeout_s': 5,
          'endpoint': 'http://127.0.0.1:8120/v1/chat/completions'}
OLLAMA = {'platform': 'ollama', 'protocol': 'ollama', 'served_model': 'm', 'timeout_s': 5,
          'context_tokens': 8192, 'endpoint': 'http://127.0.0.1:11435/api/chat'}


def call(tool, /, **arguments):
    return {'name': tool, 'arguments': arguments}


def calls(*items):
    return {'calls': list(items)}


def chunk(delta, finish=None, **extra):
    return {'choices': [{'delta': delta, 'finish_reason': finish}], **extra}


def fragment(index, arguments, **head):
    function = {'arguments': arguments}
    if 'name' in head:
        function['name'] = head.pop('name')
    return {'index': index, 'function': function, **head}


def replies(events, config=OPENAI, module=client):
    seen = {}

    def fake(url, payload, protocol, timeout_s, *args, **kwargs):
        seen['payload'] = payload
        yield from events
    with mock.patch.object(module, 'request_events', fake):
        if module is client:
            result = client.ChatClient(config).chat(
                [{'role': 'user', 'content': 'hi'}], tools.definitions(['get_part']), 64, 7, 0)
        else:
            result = adapters.HTTPAdapter(config).generate([{'role': 'user', 'content': 'hi'}], 64, 7, 0)
    return result, seen['payload']


class ClientTest(unittest.TestCase):
    def test_streamed_tool_calls_are_joined_by_index(self):
        result, payload = replies([
            chunk({'tool_calls': [fragment(0, '{"part_', name='get_part', id='a')]}),
            chunk({'tool_calls': [fragment(1, '{}', name='list_rooms', id='b')]}),
            chunk({'tool_calls': [fragment(0, 'number": "P-1001"}')]}, 'tool_calls'), {'_done': True}])
        self.assertEqual([c['name'] for c in result['calls']], ['get_part', 'list_rooms'])
        self.assertEqual(result['calls'][0]['arguments'], {'part_number': 'P-1001'})
        self.assertEqual(result['calls'][0]['id'], 'a')
        self.assertIsNotNone(result['first_call_s'])
        self.assertEqual(result['finish_reason'], 'tool_calls')
        self.assertEqual(payload['tool_choice'], 'auto')
        self.assertEqual(payload['tools'][0]['function']['name'], 'get_part')
        self.assertTrue(payload['stream_options']['include_usage'])

    def test_ollama_calls_carry_objects_and_load_options(self):
        result, payload = replies([
            {'message': {'tool_calls': [{'function': {'name': 'get_part',
                                                      'arguments': {'part_number': 'P-1001'}}}]}},
            {'message': {}, 'done': True, 'done_reason': 'stop', 'eval_count': 9, 'prompt_eval_count': 100}],
            OLLAMA)
        self.assertEqual(result['calls'][0]['arguments'], {'part_number': 'P-1001'})
        self.assertIsNone(result['calls'][0]['decode_error'])
        self.assertEqual((result['prompt_tokens'], result['completion_tokens']), (100, 9))
        self.assertEqual(payload['options']['num_ctx'], 8192)
        self.assertIs(payload['truncate'], False)
        self.assertIs(payload['shift'], False)
        self.assertNotIn('tool_choice', payload)

    def test_undecodable_and_cut_arguments_are_named(self):
        for finish, expected in (('tool_calls', 'undecodable_arguments'), ('length', 'truncated_call')):
            result, _ = replies([chunk({'tool_calls': [fragment(0, '{"a": 1, "a"', name='get_part')]}, finish)])
            self.assertEqual(result['calls'][0]['decode_error'], expected)
        self.assertEqual(client.decode_arguments('{"a": 1, "a": 2}'), (None, 'undecodable_arguments'))
        self.assertEqual(client.decode_arguments('[1]'), (None, 'undecodable_arguments'))
        self.assertEqual(client.decode_arguments('{"a": NaN}'), (None, 'undecodable_arguments'))
        self.assertEqual(client.decode_arguments(''), ({}, None))

    def test_a_text_reply_reads_like_the_ordinary_adapter(self):
        events = [chunk({'reasoning_content': 'hm'}), chunk({'content': 'Hello'}, 'stop'),
                  {'choices': [], 'usage': {'prompt_tokens': 11, 'completion_tokens': 3}}, {'_done': True}]
        mine, _ = replies(events)
        theirs, _ = replies(events, module=adapters)
        self.assertEqual(set(mine) - {'calls', 'first_call_s'}, set(theirs))
        for key in ('text', 'reasoning_chars', 'prompt_tokens', 'completion_tokens', 'token_count_source',
                    'finish_reason'):
            self.assertEqual(mine[key], theirs[key], key)

    def test_stream_without_an_end_and_server_errors(self):
        with self.assertRaises(adapters.IncompleteStream):
            replies([chunk({'content': 'x'})])
        with self.assertRaises(RuntimeError):
            replies([{'error': {'message': 'secret'}}])

    def test_request_options_cannot_replace_the_tools(self):
        config = {**OPENAI, 'request_options': {'tool_choice': 'required'}}
        with self.assertRaisesRegex(ValueError, 'request_options'):
            replies([], config)


class LoopTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.suite, cls.gold = workload.load(SUITE)
        cls.tasks = {task['id']: task for task in cls.suite['tasks']}

    def run_task(self, key, model, **kwargs):
        options = {'system_prompt': self.suite['system_prompt'], 'max_tokens': 256, 'seed': 7,
                   'temperature': 0, 'context_tokens': 8192, 'trial_timeout_s': 60, **kwargs}
        trial = loop.run_trial(self.tasks[key], self.gold[key], model, **options)
        return trial, scoring.score(self.tasks[key], self.gold[key], trial)

    def replay(self, key, turns=None, **kwargs):
        return self.run_task(key, loop.ReplayClient(turns or self.gold[key]['turns']), **kwargs)

    def test_reference_replays_pass_every_task(self):
        for key in self.tasks:
            _, result = self.replay(key)
            self.assertTrue(result['passed'], (key, result['reason_codes']))

    def test_fixture_replies_fail_for_the_declared_reason(self):
        expected = {key: gold['fixture']['first_failure'] for key, gold in self.gold.items() if 'fixture' in gold}
        self.assertEqual(len(expected), 8)
        for key, reason in expected.items():
            _, result = self.replay(key, self.gold[key]['fixture']['turns'])
            self.assertEqual((result['passed'], result['first_failure']), (False, reason), key)

    def test_every_transport_reason_comes_from_a_failed_request(self):
        seen = []
        for error in (TimeoutError(), adapters.IncompleteStream('cut'), RuntimeError('HTTP status 400'),
                      RuntimeError('HTTP status 500')):
            class Failing(loop.ReplayClient):
                def chat(self, *args, failure=error, **kwargs):
                    raise failure
            _, result = self.run_task('single-call-01', Failing([]))
            seen.append(result['first_failure'])
        self.assertEqual(sorted(seen), sorted(scoring.TRANSPORT))

    def test_baselines_pass_almost_nothing(self):
        for name, factory, expected in (('never', loop.NeverCallClient, 3), ('first', loop.FirstToolClient, 0)):
            passes = [key for key in self.tasks if self.run_task(key, factory())[1]['passed']]
            self.assertEqual(len(passes), expected, (name, passes))
            self.assertTrue(all(key.startswith('no-tool') for key in passes), passes)

    def test_history_is_echoed_with_ids_and_results(self):
        sent = []

        class Recording(loop.ReplayClient):
            def chat(self, messages, *args, **kwargs):
                sent.append(json.loads(json.dumps(messages)))
                return super().chat(messages, *args, **kwargs)
        self.run_task('parallel-02', Recording(self.gold['parallel-02']['turns']))
        history = sent[-1]
        assistant = next(m for m in history if m['role'] == 'assistant' and m.get('tool_calls'))
        answers = [m for m in history if m['role'] == 'tool']
        self.assertEqual([c['id'] for c in assistant['tool_calls']], [m['tool_call_id'] for m in answers])
        self.assertIsInstance(assistant['tool_calls'][0]['function']['arguments'], str)
        self.assertIn('lead_time_days', answers[0]['content'])

    def test_ollama_history_uses_objects_and_tool_names(self):
        messages = loop.echo('ollama', 'x', [{'id': 'i', 'name': 'get_part', 'arguments': None,
                                              'arguments_raw': '{', 'result': {'error': 'e'}}])
        self.assertEqual(messages[0]['tool_calls'][0]['function']['arguments'], {})
        self.assertEqual(messages[1], {'role': 'tool', 'tool_name': 'get_part', 'content': '{"error": "e"}'})

    def test_followups_are_sent_after_a_reply_without_calls(self):
        trial, result = self.replay('stateful-05')
        self.assertEqual([turn['followup'] for turn in trial['turns']], [False, True, False, False])
        self.assertTrue(result['passed'])

    def test_limits_stop_the_loop(self):
        repeat = calls(call('get_part', part_number='P-1001'))
        trial, _ = self.replay('single-call-01', [repeat] * 20)
        self.assertEqual(trial['loop'], 'turn_limit')
        self.assertEqual(len(trial['turns']), 2 * len(self.gold['single-call-01']['turns']) + 2)
        bad = calls(call('get_part', part_number='P-0000'))
        trial, _ = self.replay('single-call-01', [bad] * 20)
        self.assertEqual(trial['loop'], 'tool_error_limit')
        trial, _ = self.replay('single-call-01', context_tokens=512)
        self.assertEqual((trial['loop'], trial['turns']), ('context_exhausted', []))
        trial, _ = self.replay('single-call-01', trial_timeout_s=0)
        self.assertEqual(trial['loop'], 'time_limit')

    def test_transport_errors_are_recorded_not_raised(self):
        for error, code in ((TimeoutError(), 'timeout'), (adapters.IncompleteStream('x'), 'incomplete_stream'),
                            (RuntimeError('Backend HTTP status 400; x'), 'request_rejected'),
                            (RuntimeError('Backend HTTP status 500; x'), 'server_error'),
                            (ConnectionResetError(), 'server_error')):
            model = mock.Mock(protocol='openai')
            model.chat.side_effect = error
            trial, result = self.run_task('single-call-01', model)
            self.assertEqual((trial['transport'], result['passed']), (code, False), code)

    def test_drafts_abort_the_run(self):
        model = mock.Mock(protocol='openai')
        model.chat.side_effect = adapters.DraftsReported('drafts')
        with self.assertRaises(adapters.DraftsReported):
            self.run_task('single-call-01', model)


if __name__ == '__main__':
    unittest.main()
