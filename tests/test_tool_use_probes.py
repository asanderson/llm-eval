"""Lane checks and protocol probes, against scripted replies instead of a server."""
import copy
import tempfile
import unittest
from pathlib import Path

from llm_eval.experiments.tool_use import conformance, lanes, loop

CONFIG = {'platform': 'llama.cpp', 'protocol': 'openai', 'served_model': 'm', 'context_tokens': 2048,
          'endpoint': 'http://127.0.0.1:8120/v1/chat/completions'}


def case(platform='llama.cpp', tier='small', **launch):
    return {'config': {**CONFIG, 'platform': platform, 'model_sha256': 'REPLACE_WITH_LOCKED_WEIGHT_SHA256'},
            'placement': {'tier': tier, 'artifact_root': 'model', 'artifact_lock': str(Path(tempfile.gettempdir()) / 'absent.lock.json'),
                          'launch': {'model_file': 'model.gguf', 'gpu_layers': 999, **launch}}}


class LaneTest(unittest.TestCase):
    def test_koboldcpp_may_add_the_tool_template_flag(self):
        original = case('koboldcpp', extra_args=['--jinjatools'])
        kept = copy.deepcopy(original)
        self.assertIsNone(lanes.check_placement(original, '.'))
        self.assertEqual(original, kept)

    def test_other_flags_platforms_and_tiers_are_refused(self):
        for bad, message in ((case('llama.cpp', extra_args=['--jinja']), 'extra_args'),
                             (case('koboldcpp', extra_args=['--port']), 'extra_args'),
                             (case('koboldcpp', extra_args='--jinja'), 'extra_args'),
                             (case(tier='2xlarge'), '2xlarge'),
                             (case('vllm'), 'tool use measures')):
            with self.assertRaisesRegex(ValueError, message):
                lanes.check_placement(bad, '.')

    def test_lm_studio_says_whether_it_knows_the_loaded_model_as_trained_for_tools(self):
        config = {**CONFIG, 'platform': 'lmstudio'}
        known = {'vision': False, 'trained_for_tool_use': True}
        listed = {'models': [
            {'key': 'other', 'loaded_instances': [], 'capabilities': {'vision': True, 'trained_for_tool_use': False}},
            {'key': 'embedder', 'loaded_instances': [{'id': 'e'}]},
            {'key': 'llm-eval/a/m', 'loaded_instances': [{'id': 'm', 'config': {}}], 'capabilities': known}]}
        asked = []

        def fetch(method, path, body=None):
            asked.append((method, path))
            return listed
        self.assertEqual(lanes.server_report(config, fetch), {'capabilities': known})
        self.assertEqual(asked, [('GET', '/api/v1/models')])
        self.assertEqual(lanes.server_report({**config, 'served_model': 'absent'}, fetch), {})
        for malformed in ({}, {'models': None}, {'models': [None]}, {'models': [{'capabilities': known}]}):
            with self.subTest(malformed=malformed):
                self.assertEqual(lanes.server_report(config, lambda *args: malformed), {'unavailable': True})


class Server:
    """A compliant chat server in a few rules."""

    protocol = 'openai'

    def __init__(self, broken=()):
        self.broken = set(broken)

    def payload(self, messages, tools, max_tokens, seed, temperature, *, stream=True, tool_choice='auto',
                extra=None):
        return {'messages': messages, 'tools': tools, 'max_tokens': max_tokens, 'tool_choice': tool_choice,
                'stream': stream, **(extra or {})}

    def events(self, payload, timeout_s=None):
        yield {}

    def chat(self, messages, tools, max_tokens, seed, temperature, timeout_s=None, **options):
        if len(str(messages)) > 8000:
            raise RuntimeError('Backend HTTP status 400; redirects are not followed')
        names = [tool['function']['name'] for tool in tools]
        choice = options.get('tool_choice', 'auto')
        last = messages[-1]
        if max_tokens <= 16:
            return {**loop._reply('one two'), 'finish_reason': 'length'}
        if last['role'] == 'tool':
            return loop._reply('There are 420 units.')
        if 'no_calls' in self.broken or choice == 'none':
            return loop._reply('Hello.')
        text = last['content']
        if isinstance(choice, dict):
            wanted = [{'name': choice['function']['name'], 'arguments': {}}]
        elif 'inventory.lookup-part' in names:
            wanted = [{'name': 'inventory.lookup-part', 'arguments': {'part_number': 'P-1001'}}]
        elif 'file_report' in names:
            wanted = [{'name': 'file_report', 'arguments': {
                'priority': 'high', 'location': {'site': 'A', 'shelf': 3}, 'items': [{'code': 'x', 'count': 2}]}}]
        elif 'add_note' in names:
            wanted = [{'name': 'add_note', 'arguments': {'text': 'Say "hi" {now}, caf\u00e9 \u2014 done'}}]
        elif 'P-1002' in text:
            wanted = [{'name': 'get_part', 'arguments': {'part_number': p}} for p in ('P-1001', 'P-1002')]
        elif names == ['list_rooms']:
            wanted = [{'name': 'list_rooms', 'arguments': {}}]
        else:
            wanted = [{'name': 'get_part', 'arguments': {'part_number': 'P-1001'}}]
        reply = loop._reply('Checking now.' if 'Checking now' in text else '', wanted)
        for number, call in enumerate(reply['calls']):
            call['id'] = f'id{number}'
        return reply


def run(server, fetch=None, config=CONFIG):
    rows = conformance.run_checks(server, config, seed=7, temperature=0, max_tokens=256,
                                  fetch=fetch or (lambda method, path, body=None: {'prompt': '<user>get_part'}))
    return {row['check']: row['verdict'] for row in rows}


class ProbeTest(unittest.TestCase):
    def test_a_compliant_server_passes_every_check_that_applies(self):
        verdicts = run(Server())
        self.assertEqual(list(verdicts), [check for check, _ in conformance.CHECKS])
        self.assertEqual(len(verdicts), 22)
        self.assertEqual(verdicts.pop('C13'), 'not_run', 'no reasoning was produced')
        self.assertEqual(set(verdicts.values()), {'pass'}, verdicts)
        self.assertTrue(conformance.qualified(run(Server())))

    def test_a_server_that_never_calls_is_not_qualified(self):
        verdicts = run(Server(broken={'no_calls'}))
        self.assertEqual((verdicts['C1'], verdicts['C2'], verdicts['C11']), ('fail', 'fail', 'fail'))
        self.assertFalse(conformance.qualified(verdicts))

    def test_ollama_has_no_tool_choice_and_optional_ids(self):
        class Ollama(Server):
            protocol = 'ollama'

            def events(self, payload, timeout_s=None):
                yield {'_debug_info': {'rendered_template': 'system get_part'}}
        verdicts = run(Ollama(), config={**CONFIG, 'platform': 'ollama', 'protocol': 'ollama'})
        for check in ('C7', 'C8', 'C9', 'C19'):
            self.assertEqual(verdicts[check], 'unsupported_by_design', check)
        self.assertEqual(verdicts['C22'], 'pass')

    def test_an_unexposed_prompt_is_not_a_failure(self):
        def missing(method, path, body=None):
            raise ValueError('status 404')
        self.assertEqual(run(Server(), fetch=missing)['C22'], 'not_run')
        self.assertEqual(run(Server(), config={**CONFIG, 'platform': 'koboldcpp'})['C22'], 'not_run')

    def test_preflight_names_why_a_lane_cannot_run(self):
        self.assertEqual(conformance.preflight(Server(), seed=7, temperature=0, max_tokens=256)[1], None)
        self.assertEqual(conformance.preflight(Server(broken={'no_calls'}), seed=7, temperature=0,
                                               max_tokens=256)[1], 'no_structured_call')

        class Refusing(Server):
            def chat(self, *args, **kwargs):
                raise RuntimeError('Backend HTTP status 400; redirects are not followed')
        self.assertEqual(conformance.preflight(Refusing(), seed=7, temperature=0, max_tokens=256)[1],
                         'tools_rejected')

        class Forgetful(Server):
            def chat(self, messages, *args, **kwargs):
                if messages[-1]['role'] == 'tool':
                    raise RuntimeError('Backend HTTP status 500; redirects are not followed')
                return super().chat(messages, *args, **kwargs)
        self.assertEqual(conformance.preflight(Forgetful(), seed=7, temperature=0, max_tokens=256)[1],
                         'tool_result_rejected')


if __name__ == '__main__':
    unittest.main()
