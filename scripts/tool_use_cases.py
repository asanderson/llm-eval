#!/usr/bin/env python3
"""Write the tool-use cases and campaigns from experiments/tool-use/matrix.json.

Without --out this rewrites the checked-in examples: the primary model of every tier on every lane, one protocol case
for every lane and one stress case for every tier, all with unresolved provenance, and the campaigns of each OS that plan
them. With --check it only reports whether those files are current. With --out it writes an operator-owned copy for one
OS with the campaigns of the runbook (conformance, pilot, primaries, others, stress), absolute paths and the provenance
values of a pins file; an inventory that is already there is kept, with what the operator wrote into it. Nothing here
starts a server or downloads a file."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
EXPERIMENT = ROOT / 'experiments/tool-use'
EXAMPLES = ROOT / 'configs/examples/tool-use'
IN_VRAM = ('small', 'medium', 'large')
MODELS_DIR, LOCKS_DIR = '../../../models', '../../../artifacts'      # as seen from experiments/tool-use/cases
SYSTEMS = {'raider-windows': {'os_id': 'windows-11-native'},
           'raider-wsl': {'os_id': 'windows-11-wsl2-ubuntu-26.04', 'lock_root': 'REPLACE_WITH_SHARED_WINDOWS_LOCK_ROOT'},
           'raider-ubuntu': {'os_id': 'ubuntu-26.04-native'}}
HAND_WRITTEN = {'fixture': 'cases/fixture.json', 'fixture-stress': 'cases/fixture-stress.json'}


def label(model):
    """The served name of a model variant: its id and quantization in lower case."""
    return (model['id'] + '-' + model['quantization']).lower()


def case(matrix, harness, model, case_id, *, kind='evaluate', cold=False, suite_dir='..', models_dir=MODELS_DIR,
         locks_dir=LOCKS_DIR, pins=None):
    """One case of `kind` evaluate, stress or conformance. A value that a pins file does not give stays an explicit
    REPLACE placeholder, which plans and refuses to run. `cold` switches the server's prompt cache off."""
    pins = pins or {}
    tier, settings = model['tier'], matrix['tiers'][model['tier']]
    pinned = {**pins.get('models', {}).get(label(model), {}), **pins.get('harnesses', {}).get(harness['id'], {})}
    # The protocol checks offer fifty tools: with the reply they do not fit the context of the tasks.
    context = settings['context_tokens' if kind == 'evaluate' else 'stress_context_tokens']
    field = 'gpu_offload' if harness['platform'] == 'lmstudio' else 'gpu_layers'
    value = ('max' if field == 'gpu_offload' else 999) if tier in IN_VRAM else pinned.get(field, settings[field])
    where = ('every layer requested on the GPU' if tier in IN_VRAM else
             'weights split between the GPU and host memory')
    suffix = harness.get('identity_suffix') or ('nocache' if cold else None)
    artifact = model.get('artifact', label(model))
    config = {
        'platform': harness['platform'], 'protocol': harness['protocol'], 'endpoint': harness['endpoint'],
        'model_id': model['id'], 'served_model': label(model),
        'model_revision': pinned.get('model_revision', 'REPLACE_WITH_EXACT_MODEL_REVISION'),
        'model_sha256': pinned.get('model_sha256', 'REPLACE_WITH_LOCKED_WEIGHT_SHA256'),
        'template_sha256': pinned.get('template_sha256', 'REPLACE_WITH_ACTUAL_CHAT_TEMPLATE_SHA256'),
        'backend_version': pinned.get('backend_version', 'REPLACE_WITH_EXACT_BACKEND_VERSION'),
        'quantization': model['quantization'], 'context_tokens': context, 'timeout_s': settings['timeout_s'],
        'speculative_decoding': 'disabled',
        'placement_notes': f'Managed launch, {where}: {field} {value}, {matrix["threads"]} threads, context {context} tokens'}
    options = {**harness.get('request_options', {}), **({'cache_prompt': False} if cold else {})}
    if options:
        config['request_options'] = options
    launch = {'model_file': pinned.get('model_file', 'REPLACE_WITH_WEIGHT_FILE_NAME.gguf'),
              'threads': matrix['threads'], field: value}
    if harness.get('extra_args'):
        launch['extra_args'] = list(harness['extra_args'])
    placement = {'tier': tier, 'artifact_root': f'{models_dir}/{artifact}',
                 'artifact_lock': f'{locks_dir}/{artifact}.lock.json', 'launch': launch}
    if 'load_timeout_s' in settings:      # a file of tens of GiB can take longer to load than the launcher's 900 s
        placement['load_timeout_s'] = settings['load_timeout_s']
    measured = kind == 'evaluate'      # protocol checks and the stress suite run one pass without warmup
    parameters = {
        'suite': f'{suite_dir}/{matrix["stress_suite" if kind == "stress" else "suite"]}',
        'repeats': settings['repeats'] if measured else 1, 'warmups': settings['warmups'] if measured else 0,
        'seed': 7, 'temperature': 0, 'sampling': matrix['sampling'],
        'max_output_tokens': settings['max_output_tokens'], 'save_outputs': True, 'synthetic': False,
        'identity': {'harness': harness['platform'], 'model': label(model) + (f'-{suffix}' if suffix else '')},
        'config': config, 'placement': placement}
    return {'id': case_id, 'parameters': parameters}


def campaign(hardware, group, cases, mode='evaluate'):
    return {'schema_version': 2, 'id': f'tool-use-{hardware}-{group}', 'inventory': 'inventory.json',
            'phases': [{'id': 'tools', 'experiments': [{'id': 'tool-use', 'version': 1, 'mode': mode, 'cases': cases,
                                                        'hardware_configs': [hardware]}]}],
            'execution': {'max_parallel_jobs': 1, 'measurement_isolation': 'physical-host'},
            'reporting': {'on_experiment_end': True, 'include_outputs': False, 'publish': {'mode': 'none'}}}


def inventory(hardware):
    system = SYSTEMS[hardware]
    target = {'transport': 'local', 'physical_host_id': 'raider',
              **({'lock_root': system['lock_root']} if 'lock_root' in system else {})}
    return {'targets': {'raider': target},
            'hardware_configs': {hardware: {'target': 'raider', 'hardware_profile': 'msi-raider-18-hx-ai',
                                            'os_id': system['os_id']}}}


def primaries(matrix):
    """{tier: its primary model}; every tier of the matrix needs exactly one."""
    chosen = [model for model in matrix['models'] if model.get('primary')]
    by_tier = {model['tier']: model for model in chosen}
    if set(by_tier) != set(matrix['tiers']) or len(chosen) != len(by_tier):
        raise ValueError('The matrix needs exactly one primary model in every tier')
    return {tier: by_tier[tier] for tier in matrix['tiers']}


def examples(matrix):
    """The checked-in files as {path: data}."""
    files, aliases = {}, dict(HAND_WRITTEN)
    primary = primaries(matrix)
    reference = next(model for model in matrix['models'] if label(model) == matrix['protocol_models'][0])

    def add(alias, harness, model, kind):
        aliases[alias] = f'cases/{alias}.example.json'
        files[EXPERIMENT / aliases[alias]] = case(matrix, harness, model, alias, kind=kind)
        return alias

    lanes = matrix['harnesses']
    evaluate = {tier: [add(f'{lane["id"]}-{tier}', lane, model, 'evaluate') for lane in lanes]
                for tier, model in primary.items()}
    stress = [add(f'stress-{tier}', lanes[0], model, 'stress') for tier, model in primary.items()]
    conformance = [add(f'conformance-{lane["id"]}', lane, reference, 'conformance') for lane in lanes]
    files[EXPERIMENT / 'experiment.json'] = {'id': 'tool-use', 'version': 1,
                                             'modes': ['fixture', 'evaluate', 'conformance'], 'cases': aliases}
    for hardware in SYSTEMS:
        files[EXAMPLES / hardware / 'inventory.json'] = inventory(hardware)
        groups = {'conformance': (conformance, 'conformance'),
                  'in-vram': ([name for tier in IN_VRAM for name in evaluate[tier]], 'evaluate'),
                  'xlarge': (evaluate['xlarge'], 'evaluate'), 'stress': (stress, 'evaluate')}
        for group, (cases, mode) in groups.items():
            files[EXAMPLES / hardware / f'campaign-{group}.json'] = campaign(hardware, group, cases, mode)
    return files


def local(matrix, out, hardware, pins):
    """An operator-owned copy for one OS as {path: data}, with the campaigns in the order of the runbook."""
    files = {out / 'inventory.json': inventory(hardware)}
    where = {'suite_dir': EXPERIMENT.as_posix(), 'models_dir': pins.get('models_dir', (ROOT / 'models').as_posix()),
             'locks_dir': pins.get('locks_dir', (ROOT / 'artifacts').as_posix()), 'pins': pins}
    lanes = matrix['harnesses']
    native = [lane for lane in lanes if not lane.get('primaries_only')]
    primary = primaries(matrix)
    named = {label(model): model for model in matrix['models']}
    reference = named[matrix['protocol_models'][0]]
    groups = {
        'conformance': [(f'conformance-{lane["id"]}-{name}', lane, named[name], {'kind': 'conformance'})
                        for name in matrix['protocol_models'] for lane in lanes],
        'pilot': [(f'pilot-{lane["id"]}-{label(reference)}', lane, reference, {}) for lane in native]
                 + [(f'pilot-{lanes[0]["id"]}-nocache-{label(reference)}', lanes[0], reference, {'cold': True})],
        'primaries': [(f'{lane["id"]}-{tier}-{label(model)}', lane, model, {})
                      for tier, model in primary.items() for lane in lanes],
        'others': [(f'{lane["id"]}-{model["tier"]}-{label(model)}', lane, model, {})
                   for model in matrix['models'] if not model.get('primary') for lane in native],
        'stress': [(f'stress-{lane["id"]}-{tier}-{label(model)}', lane, model, {'kind': 'stress'})
                   for tier, model in primary.items() for lane in native]}
    for group, rows in groups.items():
        for name, lane, model, options in rows:
            files[out / f'{name}.json'] = case(matrix, lane, model, name, **where, **options)
        files[out / f'campaign-{group}.json'] = campaign(
            hardware, group, [f'{row[0]}.json' for row in rows],
            'conformance' if group == 'conformance' else 'evaluate')
    return files


def _object(path):
    """The JSON object in a file, or None when the file is missing or holds anything else."""
    try:
        data = json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def kept_inventory(out, hardware):
    """Whether the copy already holds an inventory for this hardware configuration. It is then left as it is: the
    operator writes the attestation into it and, for WSL, the shared lock directory."""
    existing, wanted = _object(out / 'inventory.json') or {}, inventory(hardware)
    found = existing.get('hardware_configs', {}).get(hardware) if isinstance(existing.get('hardware_configs'), dict) else None
    target = existing.get('targets', {}).get('raider') if isinstance(existing.get('targets'), dict) else None
    return (isinstance(found, dict) and isinstance(target, dict)
            and all(found.get(key) == value for key, value in wanted['hardware_configs'][hardware].items())
            and all(target.get(key) == wanted['targets']['raider'][key] for key in ('transport', 'physical_host_id')))


def text(data):
    return json.dumps(data, indent=2, ensure_ascii=False) + '\n'


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--check', action='store_true', help='Report whether the checked-in examples are current; write nothing')
    parser.add_argument('--out', type=Path, help='Write an operator-owned copy to this directory instead of the examples')
    parser.add_argument('--hardware-config', choices=sorted(SYSTEMS), help='The OS of the operator-owned copy')
    parser.add_argument('--pins', type=Path, help='JSON with the provenance values of models and harnesses for --out')
    args = parser.parse_args(argv)
    matrix = json.loads((EXPERIMENT / 'matrix.json').read_text(encoding='utf-8'))
    if args.out:
        if args.check or not args.hardware_config:
            parser.error('--out needs --hardware-config and does not combine with --check')
        pins = json.loads(args.pins.read_text(encoding='utf-8')) if args.pins else {}
        out = args.out.resolve()
        files = local(matrix, out, args.hardware_config, pins)
        if kept_inventory(out, args.hardware_config):
            del files[out / 'inventory.json']
            print('Kept the inventory.json that is there')
    else:
        if args.hardware_config or args.pins:
            parser.error('--hardware-config and --pins belong to --out')
        files = examples(matrix)
        expected = ({path for path in files if path.parent == EXPERIMENT / 'cases'}
                    | {EXPERIMENT / path for path in HAND_WRITTEN.values()})
        stale = sorted(set((EXPERIMENT / 'cases').glob('*.json')) - expected)
        changed = sorted(path for path, data in files.items()
                         if not path.is_file() or path.read_text(encoding='utf-8') != text(data))
        if args.check:
            for path in (*stale, *changed):
                print('not current:', path.relative_to(ROOT).as_posix())
            return 1 if stale or changed else 0
        for path in stale:
            path.unlink()
    for path, data in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text(data), encoding='utf-8', newline='\n')
    print(f'Wrote {len(files)} files')
    return 0


if __name__ == '__main__':
    sys.exit(main())
