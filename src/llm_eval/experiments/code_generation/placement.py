"""Size tiers of a locked artifact against the hardware profile, and the placement record of a measured run.

Every function takes plain values (a lock, the profile limits, telemetry samples, a backend log), so the tier rule and
the verdicts are checked without a GPU."""
from pathlib import Path

from llm_eval.adapters import endpoint_parts
from llm_eval.common import GIB, digest, read_json
from llm_eval.core.contracts import fields, integer
from llm_eval.core.hardware import limits
from llm_eval.experiments.hardware_fit import FULL_GPU, evidence
from llm_eval.lmstudio import IMPORT_MODES
from llm_eval.experiments.model_offloading.performance import memory_summary

TIERS = ('small', 'medium', 'large', 'xlarge', '2xlarge')
IN_VRAM = ('small', 'medium', 'large')
LANES = {'small': 'control', 'medium': 'control', 'large': 'control', 'xlarge': 'offload', '2xlarge': 'disk'}
VERDICTS = ('in_vram', 'not_in_vram', 'offloaded_resident', 'offloaded_paging', 'offloaded_unknown',
            'disk_streamed', 'disk_read_once', 'disk_unobserved', 'load_failed')
IN_VRAM_SHARE = 0.85     # of the GPU budget: the rest is for the cache, the compute buffers and what the desktop already holds
PLACEMENT_FIELDS = {'tier', 'artifact_lock', 'artifact_root', 'launch', 'load_timeout_s'}
LAUNCH_FIELDS = {'model_file', 'threads', 'gpu', 'gpu_layers', 'gpu_offload', 'import_mode'}
CAVEAT = ('The VRAM counter is device-wide (every process counts) and sampled, so a short peak can be missed. Placement is '
          'what the backend logged or reported, not a per-layer measurement. Disk reads are system-wide: they count every '
          'process, and a read of the swap file like a read of the model file.')


def boundaries(bounds):
    """The weight range of each tier in GiB for one hardware profile and OS, as (above, up to); None is unbounded."""
    total, budget, ram = bounds['gpu_total_gib'], bounds['gpu_budget_gib'], bounds['ram_budget_gib']
    return {'small': [0, total / 4], 'medium': [total / 4, total / 2], 'large': [total / 2, IN_VRAM_SHARE * budget],
            'xlarge': [total, budget + ram], '2xlarge': [budget + ram, None]}


def tier_of(weight_bytes, bounds):
    """The tier of an artifact by its weight bytes. None for weights between the large tier and the GPU's total memory:
    they fill VRAM without room for the cache, so they belong to no tier."""
    gib = weight_bytes / GIB
    for tier, (above, up_to) in boundaries(bounds).items():
        if gib > above and (up_to is None or gib <= up_to):
            return tier
    return None


def artifact_identity(lock):
    """The SHA256 a case states as config.model_sha256: the weight file's own hash for a one-file artifact, the digest
    of the lock for an artifact of several weight files (a GGUF split into parts has no single file hash)."""
    weights = [entry for entry in lock['files'] if entry.get('weight')]
    return weights[0]['sha256'] if len(weights) == 1 else digest(lock)


def check_placement(case, root):
    """Offline check of `placement` against the config, the limits of the launcher and, when the lock exists, the tier
    arithmetic. Returns the lock when it was read, else None: an example case plans before its artifact is fetched and
    locked. Everything the launcher would refuse is refused here, before a job hashes its artifact."""
    config = case['config']
    placement = fields(case['placement'], PLACEMENT_FIELDS, ['tier', 'artifact_lock', 'artifact_root', 'launch'])
    tier = placement['tier']
    if tier not in TIERS:
        raise ValueError('placement.tier must be one of: ' + ', '.join(TIERS))
    platform = config['platform']
    if platform not in FULL_GPU:
        raise ValueError('code-generation measures ' + ', '.join(sorted(FULL_GPU)) + ' in this version, not ' + platform)
    launch = fields(placement['launch'], LAUNCH_FIELDS, ['model_file'])
    if not isinstance(launch['model_file'], str) or not launch['model_file']:
        raise ValueError('placement.launch.model_file names the weight file inside the artifact root')
    field, full = FULL_GPU[platform]
    other = ({'gpu_layers', 'gpu_offload'} - {field}).pop()
    if other in launch:
        raise ValueError(f'placement.launch.{other} does not apply to {platform}; it reads {field}')
    value = launch.get(field)
    if tier in IN_VRAM:
        if type(value) is not type(full) or value != full:
            raise ValueError(f'tier {tier} asks for every layer on the GPU: set placement.launch.{field} to {full!r}')
    elif field == 'gpu_offload':
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not 0 <= value < 1:
            raise ValueError(f'tier {tier} states the share of the model it loads on the GPU: placement.launch.gpu_offload from 0 to below 1')
    elif type(value) is not int or not 0 <= value <= 998:
        raise ValueError(f'tier {tier} states the layers it places on the GPU: placement.launch.gpu_layers from 0 to 998')
    bounds = limits(config, root)
    if 'threads' in launch:
        integer(launch['threads'], 'placement.launch.threads', 1, bounds['threads'])
    if 'gpu' in launch:
        integer(launch['gpu'], 'placement.launch.gpu', 0, 64)
    if 'import_mode' in launch and (platform != 'lmstudio' or launch['import_mode'] not in IMPORT_MODES):
        raise ValueError('placement.launch.import_mode is for LM Studio: ' + ', '.join(sorted(IMPORT_MODES)))
    if endpoint_parts(config['endpoint']).hostname != '127.0.0.1':
        raise ValueError('a managed server listens on 127.0.0.1: state that address in config.endpoint')
    if 'load_timeout_s' in placement:
        integer(placement['load_timeout_s'], 'placement.load_timeout_s', 60, 86400)
    for key in ('artifact_lock', 'artifact_root'):
        if not isinstance(placement[key], str) or not placement[key]:
            raise ValueError('placement.' + key + ' must be a path')
    lock_path = Path(placement['artifact_lock'])
    if not lock_path.is_file():
        return None
    lock = read_json(lock_path)
    computed = tier_of(lock['weight_bytes'], bounds)
    size = f"{lock['weight_bytes'] / GIB:.2f} GiB"
    if computed is None:
        raise ValueError(f'{size} of weights fill the GPU without room for the cache and belong to no tier: choose another quantization')
    if computed != tier:
        raise ValueError(f'the locked weights ({size}) are tier {computed} on this hardware profile and OS, not {tier}')
    declared = config['model_sha256']
    if not declared.upper().startswith('REPLACE') and declared.lower() != artifact_identity(lock):
        raise ValueError('config.model_sha256 must be the SHA256 of the locked weight file, or the digest of the lock for several '
                         'weight files: expected ' + artifact_identity(lock))
    weights = sorted(entry['path'] for entry in lock['files'] if entry.get('weight'))
    if not launch['model_file'].upper().startswith('REPLACE') and launch['model_file'] not in weights:
        raise ValueError('placement.launch.model_file must be a weight file of the lock, such as ' + weights[0])
    return lock


def _disk_read_gib(samples):
    """The GiB the system read from the drive between the first and the last of these samples, or None. Both ends
    must hold a reading, and the counter must never go backwards between them: a disk that leaves the system-wide sum
    and comes back would make the difference of the ends an undercount."""
    reads = [sample.get('system_disk_read_bytes') for sample in samples]
    known = [value for value in reads if value is not None]
    if len(reads) < 2 or reads[0] is None or reads[-1] is None or any(later < earlier for earlier, later in zip(known, known[1:])):
        return None
    return (reads[-1] - reads[0]) / GIB


def _base(case, lock, bounds, device, baseline_used_mib, samples, log, ps, window):
    """The facts of a record. `window` is (the number of samples taken until the server was ready, the number taken
    until its last request ended): reads from the drive before the first are the load, reads between them are the run."""
    config, spec = case['config'], case['placement']
    ready, ran = window
    peak = evidence.peak_used_mib(samples, device.get('index'))
    total_mib, reserve_mib = device.get('total_mib'), bounds['reserve_mib']
    observed = None not in (total_mib, baseline_used_mib, peak)
    memory = memory_summary({'config': {'os_id': config.get('os_id', ''), 'hardware_attestation': config.get('hardware_attestation', {})}}, samples)
    return {'record': 'placement', 'schema_version': 1, 'tier': spec['tier'], 'lane': LANES[spec['tier']],
            'weight_bytes': lock['weight_bytes'], 'weight_gib': lock['weight_bytes'] / GIB,
            'weight_files': sum(bool(entry.get('weight')) for entry in lock['files']),
            'artifact_sha256': artifact_identity(lock), 'boundaries_gib': boundaries(bounds),
            'requested': {key: value for key, value in spec['launch'].items() if key != 'model_file'},
            'gpu_name': device.get('name'), 'total_mib': total_mib, 'reserve_mib': reserve_mib,
            'baseline_used_mib': baseline_used_mib, 'peak_used_mib': peak,
            'gpu_rise_mib': peak - baseline_used_mib if observed else None,
            'capacity_ok': peak <= total_mib - reserve_mib if observed else None,
            'placement': evidence.placement(log, ps), **log,
            'ollama_size_bytes': ps['size'], 'ollama_size_vram_bytes': ps['size_vram'],
            'host_paging': memory['host_paging'], 'host_paging_basis': memory['host_paging_source'],
            'sampled_swap_activity': memory['sampled_swap_activity'],
            'windows_host_used_gib_peak_attested': memory['windows_host_used_gib_peak_attested'],
            'sample_scope': memory['sample_scope'], 'disk_read_gib': _disk_read_gib(samples),
            'disk_read_load_gib': _disk_read_gib(samples[:ready]),
            'disk_read_run_gib': _disk_read_gib(samples[max(ready - 1, 0):ran]), 'caveat': CAVEAT}


def record(case, lock, bounds, device, baseline_used_mib, samples, log_text, ps, window=None):
    """The placement record of a run that answered requests, and whether it kept the contract of its tier (`conforms`).

    Inside VRAM (small, medium, large) the hardware-fit verdict decides: capacity, placement and the rise of memory use.
    Beyond VRAM a run cannot be inside it by construction. For xlarge the verdict says whether memory was paged while
    it ran: the swap counters of the system the server runs in show paging, and only the host itself, or an operator
    who watched it, rules paging out. For 2xlarge the verdict says whether the weights were read from the drive again
    while it ran: more bytes read after the server was ready than the weights hold cannot be one reading of the file.
    Any tier fails when the sampled peak crossed the VRAM reserve: the driver may then have spilled into shared memory,
    which the tier does not measure. Without `window` every sample counts as the run."""
    log = evidence.parse_backend_log(log_text)
    result = _base(case, lock, bounds, device, baseline_used_mib, samples, log, ps, window or (1, len(samples)))
    tier = result['tier']
    if tier in IN_VRAM:
        verdict = evidence.verdict(result['weight_bytes'] / 2 ** 20, result['total_mib'], result['reserve_mib'],
                                   baseline_used_mib, result['peak_used_mib'], log, ps)
        result.update(verdict='in_vram' if verdict['in_vram'] else 'not_in_vram', reason=verdict['reason'], conforms=verdict['in_vram'])
        return result
    if tier == 'xlarge':
        paged = 'observed' in (result['host_paging'], result['sampled_swap_activity'])
        verdict = ('offloaded_paging' if paged else
                   'offloaded_resident' if result['host_paging'] in ('none', 'none_detected') else 'offloaded_unknown')
    else:
        read = result['disk_read_run_gib']
        verdict = 'disk_unobserved' if read is None else 'disk_streamed' if read > result['weight_gib'] else 'disk_read_once'
    exceeded = result['capacity_ok'] is False
    result.update(verdict=verdict, reason='vram_reserve_exceeded' if exceeded else None, conforms=not exceeded)
    return result


def refused(case, lock, bounds, device, baseline_used_mib, reason):
    """The record of an in-VRAM run that was not started, because the reading before the launch already decides it:
    no GPU reading to judge by, or weights larger than the free VRAM."""
    log = evidence.parse_backend_log('')
    result = _base(case, lock, bounds, device, baseline_used_mib, [], log, {'size': None, 'size_vram': None}, (0, 0))
    result.update(verdict='not_in_vram', reason=reason, conforms=False)
    return result


def unstarted(case, lock, bounds, device, baseline_used_mib, samples, log_text, error_type, fallback='backend_start_failed'):
    """The record of a run whose backend answered no request: it never became ready, it could not load the model, or
    it answered every request with an error. The reason is what the backend log shows, else `fallback`. There is no
    run to place, so every reading counts as the load."""
    log = evidence.parse_backend_log(log_text)
    result = _base(case, lock, bounds, device, baseline_used_mib, samples, log, {'size': None, 'size_vram': None},
                   (len(samples), len(samples)))
    result.update(verdict='load_failed', reason=evidence.load_failure(log_text) or fallback, error_type=error_type, conforms=False)
    return result
