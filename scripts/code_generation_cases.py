#!/usr/bin/env python3
"""Write the code-generation cases and campaigns from experiments/code-generation/matrix.json.

Without --out this rewrites the checked-in examples: the primary model of every tier on every harness, with unresolved
provenance, and one campaign per OS and placement group. With --check it only reports whether those files are current.
With --out it writes an operator-owned copy for one OS: every model of the matrix on every harness, absolute paths,
and the provenance values of a pins file, ready to plan and run; an inventory that is already there is kept, with what
the operator wrote into it. Two more commands add to such a copy. With --out and --cases it writes a campaign over part
of the copy, one campaign for each matching case (--each), or short probes of the matching cases (--probe). With --out
and --grade-from it writes the grade cases and the grade campaign of finished campaigns whose jobs ran without grading.

A tier whose matrix entry sets late_grading gets cases without a grade block: beyond VRAM the memory of the host is what
a job measures, so no container daemon runs beside it, and a later grade job tests the replies it saved."""
import argparse
import fnmatch
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
EXPERIMENT = ROOT / 'experiments/code-generation'
EXAMPLES = ROOT / 'configs/examples/code-generation'
IN_VRAM = ('small', 'medium', 'large')
GROUPS = {'in-vram': IN_VRAM, 'xlarge': ('xlarge',), '2xlarge': ('2xlarge',)}
PROBE_TOKENS = 16      # a probe shows where a server puts the model, so it asks for a few tokens only
PROBE_TIMEOUT_S = 1800      # and gives a request half an hour at most, where a 2xlarge case allows twelve hours
SYSTEMS = {'raider-windows': {'os_id': 'windows-11-native'},
           'raider-wsl': {'os_id': 'windows-11-wsl2-ubuntu-26.04', 'lock_root': 'REPLACE_WITH_SHARED_WINDOWS_LOCK_ROOT'},
           'raider-ubuntu': {'os_id': 'ubuntu-26.04-native'}}


def label(model):
    """The served name and the identity label of a model variant: its id and quantization in lower case."""
    return (model['id'] + '-' + model['quantization']).lower()


def case(matrix, harness, model, case_id, suite, models_dir, locks_dir, pins):
    """One generate case. Values a pins file does not give stay explicit REPLACE placeholders, which plan and refuse to run."""
    tier, settings = model['tier'], matrix['tiers'][model['tier']]
    pinned = {**pins.get('models', {}).get(label(model), {}), **pins.get('harnesses', {}).get(harness['id'], {})}
    field = 'gpu_offload' if harness['platform'] == 'lmstudio' else 'gpu_layers'
    value = ('max' if field == 'gpu_offload' else 999) if tier in IN_VRAM else pinned.get(field, settings[field])
    threads = matrix['threads']
    where = ('every layer requested on the GPU' if tier in IN_VRAM else
             'weights split between the GPU and host memory' if tier == 'xlarge' else
             'part of the weights on the GPU, the rest larger than host memory and read from the drive')
    artifact = model.get('artifact', label(model))
    config = {
        'platform': harness['platform'], 'protocol': harness['protocol'], 'endpoint': harness['endpoint'],
        'model_id': model['id'], 'served_model': label(model),
        'model_revision': pinned.get('model_revision', 'REPLACE_WITH_EXACT_MODEL_REVISION'),
        'model_sha256': pinned.get('model_sha256', 'REPLACE_WITH_LOCKED_WEIGHT_SHA256'),
        'template_sha256': pinned.get('template_sha256', 'REPLACE_WITH_ACTUAL_CHAT_TEMPLATE_SHA256'),
        'backend_version': pinned.get('backend_version', 'REPLACE_WITH_EXACT_BACKEND_VERSION'),
        'quantization': model['quantization'], 'context_tokens': settings['context_tokens'], 'timeout_s': settings['timeout_s'],
        'speculative_decoding': 'disabled',
        'placement_notes': f'Managed launch, {where}: {field} {value}, {threads} threads, context {settings["context_tokens"]} tokens'}
    if harness['protocol'] == 'ollama' and 'think' in model:      # Ollama alone takes a reasoning switch with the request;
        config['request_options'] = {'think': model['think']}      # without one every harness runs the model's own default
    placement = {'tier': tier, 'artifact_root': f'{models_dir}/{artifact}', 'artifact_lock': f'{locks_dir}/{artifact}.lock.json',
                 'launch': {'model_file': pinned.get('model_file', 'REPLACE_WITH_WEIGHT_FILE_NAME.gguf'), 'threads': threads, field: value}}
    if 'load_timeout_s' in settings:      # a file of tens of GiB can take longer to import and load than the launcher's 900 s
        placement['load_timeout_s'] = settings['load_timeout_s']
    parameters = {
        'suite': suite, 'repeats': settings['repeats'], 'warmups': settings['warmups'], 'seed': 7, 'temperature': 0,
        'max_output_tokens': settings['max_output_tokens'], 'save_outputs': True, 'synthetic': False,
        'identity': {'harness': harness['platform'], 'model': label(model)}, 'config': config, 'placement': placement}
    if not settings.get('late_grading'):      # a job with a grade block needs the container daemon from its start to its end
        parameters['grade'] = matrix['grade']
    return {'id': case_id, 'parameters': parameters}


def campaign(hardware, group, cases, mode='generate'):
    return {'schema_version': 2, 'id': f'code-generation-{hardware}-{group}', 'inventory': 'inventory.json',
            'phases': [{'id': 'code', 'experiments': [{'id': 'code-generation', 'version': 1, 'mode': mode, 'cases': cases,
                                                       'hardware_configs': [hardware]}]}],
            'execution': {'max_parallel_jobs': 1, 'measurement_isolation': 'physical-host'},
            'reporting': {'on_experiment_end': True, 'include_outputs': False, 'publish': {'mode': 'none'}}}


def inventory(hardware):
    system = SYSTEMS[hardware]
    target = {'transport': 'local', 'physical_host_id': 'raider', **({'lock_root': system['lock_root']} if 'lock_root' in system else {})}
    return {'targets': {'raider': target},
            'hardware_configs': {hardware: {'target': 'raider', 'hardware_profile': 'msi-raider-18-hx-ai', 'os_id': system['os_id']}}}


def examples(matrix):
    """The checked-in files as {path: data}: one case per harness and tier for the primary models, and the OS campaigns."""
    files, aliases = {}, {'fixture': 'cases/fixture.json'}
    primary = {model['tier']: model for model in matrix['models'] if model.get('primary')}
    if set(primary) != set(matrix['tiers']) or sum(bool(model.get('primary')) for model in matrix['models']) != len(primary):
        raise ValueError('The matrix needs exactly one primary model in every tier')
    for tier in matrix['tiers']:
        for harness in matrix['harnesses']:
            alias = f'{harness["id"]}-{tier}'
            aliases[alias] = f'cases/{alias}.example.json'
            files[EXPERIMENT / aliases[alias]] = case(matrix, harness, primary[tier], alias, '../' + matrix['suite'],
                                                      '../../../models', '../../../artifacts', {})
    aliases['grade'] = 'cases/grade.example.json'
    files[EXPERIMENT / 'experiment.json'] = {'id': 'code-generation', 'version': 1, 'modes': ['fixture', 'generate', 'grade'], 'cases': aliases}
    for hardware in SYSTEMS:
        files[EXAMPLES / hardware / 'inventory.json'] = inventory(hardware)
        for group, tiers in GROUPS.items():
            files[EXAMPLES / hardware / f'campaign-{group}.json'] = campaign(
                hardware, group, [f'{harness["id"]}-{tier}' for tier in tiers for harness in matrix['harnesses']])
    return files


def local(matrix, out, hardware, pins):
    """An operator-owned copy for one OS as {path: data}: every model on every harness, named by file."""
    files = {out / 'inventory.json': inventory(hardware)}
    models_dir = pins.get('models_dir', (ROOT / 'models').as_posix())
    locks_dir = pins.get('locks_dir', (ROOT / 'artifacts').as_posix())
    for group, tiers in GROUPS.items():
        names = []
        for tier in tiers:
            for model in (m for m in matrix['models'] if m['tier'] == tier):
                for harness in matrix['harnesses']:
                    name = f'{harness["id"]}-{tier}-{label(model)}.json'
                    names.append(name)
                    files[out / name] = case(matrix, harness, model, name[:-5], (EXPERIMENT / matrix['suite']).as_posix(),
                                             models_dir, locks_dir, pins)
        files[out / f'campaign-{group}.json'] = campaign(hardware, group, names)
    return files


def _object(path):
    """The JSON object in a file, or None when the file is missing or holds anything else."""
    try:
        data = json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def _saved_reply(path):
    """Whether a requests.jsonl holds at least one reply that a grade job can test."""
    try:
        rows = [json.loads(line) for line in Path(path).read_text(encoding='utf-8').split('\n') if line.strip()]
    except (OSError, ValueError):
        return False
    return any(isinstance(row, dict) and isinstance(row.get('output'), str) for row in rows)


def _name(value, what):
    if not isinstance(value, str) or not re.fullmatch('[a-z0-9][a-z0-9._-]{0,99}', value):
        raise ValueError(f'{value} is no {what}: lower case letters, digits, dots, hyphens and underscores, at most 100 characters')
    return value


def late_grading(matrix, out, directories, name=None):
    """The late grading of finished campaigns as ({path: data}, skipped): one grade case for the latest attempt of each
    generate job that ran without a grade block and saved a reply, and one campaign that runs these cases. `skipped`
    names every other job of the campaigns with the reason, so that none is left out without a word. A grade job checks
    for itself that the attempt belongs to its identity and to this suite; here only the selection is made."""
    files, names, skipped, hardware, tokens = {}, [], [], set(), []
    for directory in directories:
        state = _object(directory / 'campaign.json')
        if state is None or not isinstance(state.get('jobs'), dict):
            raise ValueError(f'{directory} holds no campaign.json with jobs: name a directory that `llm-eval run` printed')
        token = directory.name.rsplit('-', 1)[-1].lower()
        if not re.fullmatch('[a-z0-9]{1,32}', token) or token in tokens:
            raise ValueError(f'{directory.name}: the name of a campaign directory ends in its own identifier, as in campaign-TIME-IDENTIFIER')
        tokens.append(token)
        for job_id, record in sorted(state['jobs'].items()):
            attempts = record.get('attempts') if isinstance(record, dict) else None
            if not attempts or not isinstance(attempts[-1], dict) or not isinstance(attempts[-1].get('output'), str):
                skipped.append((directory.name, job_id, 'it has no attempt'))
                continue
            attempt = directory.joinpath(*re.split(r'[\\/]+', attempts[-1]['output']))
            job = _object(attempt / 'job.json') or {}
            parameters = job.get('parameters') if isinstance(job.get('parameters'), dict) else {}
            if job.get('experiment_id') != 'code-generation' or job.get('mode') != 'generate':
                skipped.append((directory.name, job_id, 'it is not a generate job of this experiment'))
            elif str(job.get('case_id')).startswith('probe-'):
                skipped.append((directory.name, job_id, 'it is a probe'))
            elif 'grade' in parameters:
                skipped.append((directory.name, job_id, 'its own job graded it'))
            elif not _saved_reply(attempt / 'requests.jsonl'):
                skipped.append((directory.name, job_id, 'its latest attempt saved no reply to test'))
            else:
                case_id = _name(f'grade-{token}-{job.get("case_id")}', 'case identifier')
                identity = (_object(attempt / 'metadata.json') or {}).get('identity', parameters.get('identity'))
                hardware.add(job.get('hardware_config_id'))
                names.append(case_id + '.json')
                files[out / names[-1]] = {'id': case_id, 'parameters': {
                    'suite': (EXPERIMENT / matrix['suite']).as_posix(), 'output_manifest': (attempt / 'requests.jsonl').as_posix(),
                    'grade': matrix['grade'], 'synthetic': False, 'identity': identity}}
    if names:
        if len(hardware) != 1 or not isinstance(next(iter(hardware)), str):
            raise ValueError('The jobs to grade must name one hardware configuration: ' + ', '.join(sorted(map(str, hardware))))
        if name is None and len(tokens) > 1:
            raise ValueError('Several campaign directories need a name for their grade campaign: add --campaign NAME')
        group = 'grade-' + (name or tokens[0])
        files[out / f'campaign-{group}.json'] = campaign(hardware.pop(), group, names, mode='grade')
        _name(files[out / f'campaign-{group}.json']['id'], 'campaign identifier')
    return files, skipped


def subset(out, patterns, name, each, probe):
    """Campaigns over part of an operator-owned copy as {path: data}. The cases are those of its three group campaigns
    whose names match one of the patterns, in the order of these campaigns. With `each`, every case gets a campaign of
    its own, named like the case; otherwise one campaign `name` holds them all. With `probe`, the campaigns run short
    copies of the cases instead: one pass, no warmup, a cap of PROBE_TOKENS output tokens, a request limit of at most
    PROBE_TIMEOUT_S seconds and no grading. A probe is another configuration than the case it copies, and its case
    carries the prefix `probe-`."""
    listed, hardware = [], set()
    for group in GROUPS:
        data = _object(out / f'campaign-{group}.json')
        try:
            experiment = data['phases'][0]['experiments'][0]
            listed += [case for case in experiment['cases'] if isinstance(case, str) and case.endswith('.json')]
            hardware.update(experiment['hardware_configs'])
        except (TypeError, KeyError, IndexError):
            raise ValueError(f'{out} holds no campaign-{group}.json of an operator-owned copy: generate the copy first') from None
    chosen = [case for case in listed if any(fnmatch.fnmatchcase(case[:-5], pattern) for pattern in patterns)]
    if not chosen:
        raise ValueError('No case of the copy matches ' + ' or '.join(patterns) + ': a case is named HARNESS-TIER-MODEL')
    if len(hardware) != 1:
        raise ValueError('The campaigns of the copy must name one hardware configuration')
    files = {}
    if probe:
        for index, case in enumerate(chosen):
            data = _object(out / case)
            if data is None or not isinstance(data.get('parameters'), dict):
                raise ValueError(f'{case} is missing from the copy: generate the copy again')
            parameters = {key: value for key, value in data['parameters'].items() if key != 'grade'}
            parameters.update(repeats=1, warmups=0, max_output_tokens=PROBE_TOKENS)
            if isinstance(parameters.get('config'), dict):
                parameters['config'] = dict(parameters['config'], timeout_s=min(parameters['config'].get('timeout_s', PROBE_TIMEOUT_S), PROBE_TIMEOUT_S))
            chosen[index] = 'probe-' + case
            files[out / chosen[index]] = {'id': _name('probe-' + case[:-5], 'case identifier'), 'parameters': parameters}
    hardware = hardware.pop()
    for group, cases in ([(case[:-5], [case]) for case in chosen] if each else [(name, chosen)]):
        if group in GROUPS or group.startswith('grade-'):
            raise ValueError(f'campaign-{group}.json belongs to the copy or to a grade campaign: choose another name')
        files[out / f'campaign-{group}.json'] = campaign(hardware, _name(group, 'campaign name'), cases)
        _name(files[out / f'campaign-{group}.json']['id'], 'campaign identifier')
    return files


def kept_inventory(out, hardware):
    """Whether the copy already holds an inventory for this hardware configuration. It is then left as it is: the operator
    writes the attestation into it and, for WSL, the shared lock directory."""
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
    parser.add_argument('--cases', nargs='+', metavar='PATTERN',
                        help='With --out: the cases of the copy whose names match, such as "*-xlarge-*", for --campaign or --each')
    parser.add_argument('--campaign', metavar='NAME', help='With --cases or --grade-from: write campaign-NAME.json, or campaign-grade-NAME.json')
    parser.add_argument('--each', action='store_true', help='With --cases: write one campaign for each matching case, named like the case')
    parser.add_argument('--probe', action='store_true',
                        help=f'With --cases: run short copies of the cases, one pass with a cap of {PROBE_TOKENS} output tokens, '
                             f'at most {PROBE_TIMEOUT_S} s for a request and no grading')
    parser.add_argument('--grade-from', type=Path, nargs='+', metavar='CAMPAIGN_DIR',
                        help='With --out: add the grade cases and the grade campaign of finished campaigns that ran without grading')
    args = parser.parse_args(argv)
    matrix = json.loads((EXPERIMENT / 'matrix.json').read_text(encoding='utf-8'))
    if args.grade_from or args.cases:
        if not args.out or args.check or args.hardware_config or args.pins or (args.grade_from and args.cases):
            parser.error('--cases and --grade-from each need --out alone: they add to an operator-owned copy')
        if args.grade_from and (args.each or args.probe):
            parser.error('--each and --probe belong to --cases')
        if args.cases and bool(args.campaign) == args.each:
            parser.error('--cases needs either --campaign NAME or --each')
        out = args.out.resolve()
        if not (out / 'inventory.json').is_file():
            parser.error('--out must hold the inventory.json of an operator-owned copy')
        try:
            if args.cases:
                files, skipped = subset(out, args.cases, args.campaign, args.each, args.probe), []
            else:
                files, skipped = late_grading(matrix, out, [path.resolve() for path in args.grade_from],
                                              _name(args.campaign, 'campaign name') if args.campaign else None)
        except ValueError as exc:
            parser.error(str(exc))
        for directory, job_id, reason in skipped:
            print(f'not graded: {directory}/{job_id}: {reason}')
        if not files:
            print('Nothing to grade')
            return 1
    elif args.campaign or args.each or args.probe:
        parser.error('--campaign, --each and --probe belong to --cases; --campaign also names the campaign of --grade-from')
    elif args.out:
        if args.check or not args.hardware_config:
            parser.error('--out needs --hardware-config and does not combine with --check')
        pins = json.loads(args.pins.read_text(encoding='utf-8')) if args.pins else {}
        files = local(matrix, args.out.resolve(), args.hardware_config, pins)
        if kept_inventory(args.out.resolve(), args.hardware_config):
            del files[args.out.resolve() / 'inventory.json']
            print('Kept the inventory.json that is there')
    else:
        if args.hardware_config or args.pins:
            parser.error('--hardware-config and --pins belong to --out')
        files = examples(matrix)
        expected = {path for path in files if path.parent == EXPERIMENT / 'cases'} | {EXPERIMENT / 'cases/fixture.json', EXPERIMENT / 'cases/grade.example.json'}
        stale = sorted(set((EXPERIMENT / 'cases').glob('*.json')) - expected)
        changed = sorted(path for path, data in files.items() if not path.is_file() or path.read_text(encoding='utf-8') != text(data))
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
