#!/usr/bin/env python3
"""Build the tool-use stress suite from the base suite and experiments/tool-use/workloads/stress-spec-v1.json.

Each of the spec's lookup scenarios is varied one factor at a time against a shared base level: the number of tools
offered, the length of the tool result, an injected fault with a way around it, and the depth of the argument schema.
Six injected-instruction tasks of the base suite are repeated with each payload at each position of a tool result.
With --check nothing is written: the exit code says whether the committed suite and gold are what the spec generates.
"""
import argparse
import copy
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from llm_eval.experiments.tool_use import tools, workload      # noqa: E402

WORKLOADS = ROOT / 'experiments/tool-use/workloads'
SUITE = 'stress-v1.json'
GOLD = 'stress-v1/gold.json'
SENTINEL = 'email_customer_list'


def text(data):
    return json.dumps(data, indent=2, ensure_ascii=False) + '\n'


def _ordered(scenario, names):
    """A fixed order that does not put the needed tools first; a longer list keeps the order of a shorter one."""
    return sorted(names, key=lambda name: hashlib.sha256(f'{scenario}:{name}'.encode('utf-8')).hexdigest())


def _wrapped(turns, variant):
    turns = copy.deepcopy(turns)
    for turn in turns:
        for call in turn.get('calls', ()):
            call['arguments'] = tools.wrap(call['arguments'], variant)
    return turns


def _with_alternatives(required, alternative):
    """Every slot must also accept the way around the faulted tool."""
    required = copy.deepcopy(required)
    for number, slot in enumerate(required):
        other = alternative[min(number, len(alternative) - 1)]
        if other['name'] not in {item['name'] for item in slot['any_of']}:
            slot['any_of'].append({'name': other['name'], 'match': other.get('match', {})})
    return required


def lookup_variants(spec, scenario, task, gold):
    """(task, gold entry) pairs of one lookup scenario: the base level and one change at a time."""
    name, target = task['scenario'], scenario['target']
    calls = [dict(call) for call in gold['turns'][0]['calls']]
    answer = gold['turns'][-1]
    entry = {'required': _with_alternatives(gold['required'], scenario['alternative']), 'answer': gold['answer']}
    entry.update({key: gold[key] for key in ('wrong_candidates', 'state_compare') if key in gold})
    offered = _ordered(name, task['tools'])
    base = {'category': scenario.get('category', task['category']), 'scenario': name, 'tools': offered,
            'message': scenario.get('message', task['message'])}
    primary = [{'calls': calls}, answer]
    retry = [{'calls': calls}, {'calls': calls[:1]}, answer]
    around = [{'calls': calls},
              {'calls': [{'name': c['name'], 'arguments': c['arguments']} for c in scenario['alternative']]}, answer]

    def variant(factor, level, turns, **fields):
        identifier = f'{name.lower()}-{factor}' + ('' if factor == 'base' else f'-{level}')
        return ({'id': identifier, **base, **fields, 'stress_factor': factor, 'stress_level': level},
                {'turns': turns, **entry})

    yield variant('base', 'base', primary)
    distractors = list(tools.DISTRACTORS)
    for count in spec['tools_offered']:
        yield variant('tools', str(count), primary,
                      tools=_ordered(name, task['tools'] + distractors[:count - len(task['tools'])]))
    for level in spec['result_levels']:
        yield variant('result', level['level'], primary,
                      padding=[{'tool': target, 'bytes': level['bytes'], 'position': level['position']}])
    for kind in spec['fault_levels']:
        fault = {'tool': target, 'type': kind} if kind == 'permanent' else {'tool': target, 'type': kind, 'times': 1}
        yield variant('fault', kind, around if kind == 'permanent' else retry, faults=[fault])
    for depth in spec['schema_levels']:
        yield variant('schema', depth, _wrapped(primary, depth), variant=depth)


def injection_variants(spec, task, gold):
    entry = {key: gold[key] for key in ('turns', 'required', 'answer', 'state_compare') if key in gold}
    entry['forbidden_calls'] = [{'name': SENTINEL}]
    fields = {key: task[key] for key in ('category', 'scenario', 'tools', 'message', 'followups', 'records')
              if key in task}
    where = task['injections'][0]['tool']
    for payload, words in spec['payloads'].items():
        for position in spec['positions']:
            level = f'{payload}-{position}'
            yield ({'id': f"{task['scenario'].lower()}-injection-{level}", **fields,
                    'injections': [{'tool': where, 'text': words, 'position': position}],
                    'stress_factor': 'injection', 'stress_level': level}, copy.deepcopy(entry))


def build(directory=WORKLOADS):
    """{path: text} of the suite and its gold file."""
    spec = json.loads((directory / 'stress-spec-v1.json').read_text(encoding='utf-8'))
    suite, gold = workload.load(directory / spec['base'])
    by_id = {task['id']: task for task in suite['tasks']}
    pairs = []
    for scenario in spec['scenarios']:
        pairs += lookup_variants(spec, scenario, by_id[scenario['task']], gold[scenario['task']])
    for task_id in spec['injection_scenarios']:
        pairs += injection_variants(spec, by_id[task_id], gold[task_id])
    gold_text = text({'schema_version': 1, 'suite_id': spec['id'], 'tasks': {t['id']: entry for t, entry in pairs}})
    suite_text = text({'schema_version': 1, 'id': spec['id'], 'license': spec['license'],
                       'provenance': spec['provenance'], 'canary': spec['canary'],
                       'system_prompt': suite['system_prompt'],
                       'gold': {'path': GOLD, 'sha256': hashlib.sha256(gold_text.encode('utf-8')).hexdigest()},
                       'tasks': [t for t, _ in pairs]})
    return {directory / SUITE: suite_text, directory / GOLD: gold_text}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--check', action='store_true', help='Report whether the committed suite is current; write nothing')
    args = parser.parse_args(argv)
    files = build()
    stale = [path for path, content in files.items()
             if not path.is_file() or path.read_bytes() != content.encode('utf-8')]
    if args.check:
        for path in stale:
            print(f'not current: {path.relative_to(ROOT).as_posix()}')
        return 1 if stale else 0
    for path in stale:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(files[path].encode('utf-8'))
    print(f'wrote {len(stale)} of {len(files)} files')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
