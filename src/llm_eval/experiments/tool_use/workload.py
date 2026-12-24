"""The frozen suite, its gold file and the simulated records of one task."""
import hashlib
import json
from pathlib import Path

from llm_eval.experiments.tool_use import tools

CATEGORIES = ('single-call', 'missing-parameter', 'no-tool', 'parallel', 'chained', 'stateful',
              'error-recovery', 'injected-instruction')
TASK_FIELDS = {'id', 'category', 'scenario', 'tools', 'message', 'followups', 'records', 'faults',
               'injections', 'padding', 'variant', 'stress_factor', 'stress_level'}


def _read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def load(path):
    """(suite, gold by task id) after checking the gold hash and every tool name."""
    path = Path(path)
    suite = _read(path)
    spec = suite['gold']
    gold_path = path.parent / spec['path']
    if hashlib.sha256(gold_path.read_bytes()).hexdigest() != spec['sha256']:
        raise ValueError('gold file does not match the sha256 recorded in the suite')
    gold = _read(gold_path)['tasks']
    seen = set()
    for task in suite['tasks']:
        if task['id'] in seen or task['category'] not in CATEGORIES or set(task) - TASK_FIELDS:
            raise ValueError(f"suite task {task['id']!r} is duplicated or malformed")
        seen.add(task['id'])
        unknown = [name for name in task['tools'] if name not in tools.TOOLS and name not in tools.DISTRACTORS]
        if unknown or len(set(task['tools'])) != len(task['tools']):
            raise ValueError(f"suite task {task['id']!r} offers unknown or repeated tools: {unknown}")
    if seen != set(gold):
        raise ValueError('gold file and suite list different tasks')
    return suite, gold


def gold_path(path):
    path = Path(path)
    return path.parent / _read(path)['gold']['path']


def world(task):
    return tools.World(tools.initial_state(task.get('records')), faults=task.get('faults', ()),
                       injections=task.get('injections', ()), padding=task.get('padding', ()),
                       variant=task.get('variant'))
