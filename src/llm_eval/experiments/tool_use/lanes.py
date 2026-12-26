"""The server lane a job measures, and what that server reports about itself."""
import hashlib
import http.client
import json

from llm_eval.adapters import endpoint_parts
from llm_eval.experiments.code_generation import placement as tiers

PLATFORMS = ('llama.cpp', 'ik_llama.cpp', 'koboldcpp', 'lmstudio', 'ollama')
TEMPLATE_FLAGS = ('--jinja', '--jinjatools')      # what a case may add to a KoboldCpp launch
REASONING_FIELDS = ('think', 'reasoning_effort', 'chat_template_kwargs', 'reasoning_budget')


def check_placement(case, root):
    """Check `placement` as code generation does, after taking out the template flags it does not know."""
    placement = case.get('placement')
    platform = case['config'].get('platform')
    if platform not in PLATFORMS:
        raise ValueError('tool use measures ' + ', '.join(PLATFORMS) + f', not {platform}')
    if not isinstance(placement, dict) or not isinstance(placement.get('launch'), dict):
        raise ValueError('placement needs a launch object')
    if placement.get('tier') == '2xlarge':
        raise ValueError('tool use does not measure tier 2xlarge')
    launch = dict(placement['launch'])
    extra = launch.pop('extra_args', [])
    if extra and (platform != 'koboldcpp' or not isinstance(extra, list)
                  or any(item not in TEMPLATE_FLAGS for item in extra)):
        raise ValueError('placement.launch.extra_args is for KoboldCpp: ' + ', '.join(TEMPLATE_FLAGS))
    return tiers.check_placement(dict(case, placement=dict(placement, launch=launch)), root)


def request(config, method, path, body=None, timeout_s=60):
    """One JSON request to the loopback server; anything but a 200 object is a ValueError."""
    parts = endpoint_parts(config['endpoint'])
    connection = http.client.HTTPConnection(parts.hostname, parts.port or 80, timeout=timeout_s)
    try:
        connection.request(method, path, None if body is None else json.dumps(body).encode('utf-8'),
                           {'Content-Type': 'application/json'})
        response = connection.getresponse()
        if response.status != 200:
            raise ValueError(f'status {response.status}')
        data = json.loads(response.read(4 * 1024 * 1024))
    finally:
        connection.close()
    if not isinstance(data, dict):
        raise ValueError('not an object')
    return data


def server_report(config, fetch=None):
    """What the server says about how it renders tools. A field it does not give stays absent."""
    fetch = fetch or (lambda method, path, body=None: request(config, method, path, body))
    try:
        if config['platform'] == 'ollama':
            data = fetch('POST', '/api/show', {'model': config['served_model']})
            report = {key: data[key] for key in ('capabilities', 'renderer', 'parser') if key in data}
            template = data.get('template')
        elif config['platform'] in ('llama.cpp', 'ik_llama.cpp'):
            data = fetch('GET', '/props')
            report = {key: data[key] for key in ('chat_template_caps', 'build_info') if key in data}
            template = data.get('chat_template')
        elif config['platform'] == 'lmstudio':
            # Whether LM Studio knows the model as trained for tools, or shows them in a prompt of its own.
            data = fetch('GET', '/api/v1/models')
            report = {'capabilities': model['capabilities'] for model in data['models']
                      if 'capabilities' in model
                      and any(item['id'] == config['served_model'] for item in model['loaded_instances'])}
            template = None
        else:
            return {}
    except (OSError, http.client.HTTPException, ValueError, KeyError, TypeError):
        return {'unavailable': True}
    if isinstance(template, str):
        report['template_sha256'] = hashlib.sha256(template.encode('utf-8')).hexdigest()
    return report


def record(case, report):
    """The lane as it was measured: server, launch choices, reasoning level and history policy."""
    config = case.get('config', {})
    launch = case.get('placement', {}).get('launch', {})
    options = config.get('request_options', {})
    return {'platform': config.get('platform'), 'protocol': config.get('protocol'),
            'launch': {key: launch[key] for key in ('gpu_layers', 'gpu_offload', 'threads', 'extra_args')
                       if key in launch},
            'reasoning': {key: options[key] for key in REASONING_FIELDS if key in options},
            'prompt_cache': options.get('cache_prompt', 'server_default'),
            'history': 'reasoning_dropped', 'server': report}
