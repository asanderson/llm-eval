"""One embedding request to a loopback server. A reply is checked completely before any vector is used."""
import time

from llm_eval import adapters
from .vectors import hash_vector, unit


def request_payload(config, texts):
    """The request body. Gold judgments never reach this function: it sees prefixed input text only."""
    extra = dict(config.get('request_options', {}))
    if config['protocol'] == 'ollama':
        # An encoder embeds an input in one physical batch, so the batch is raised with the context:
        # the smaller of the two would otherwise be the real input limit.
        options = {**extra.pop('options', {}), 'num_ctx': config['context_tokens'], 'num_batch': config['context_tokens']}
        return {'model': config['served_model'], 'input': texts, 'truncate': False, 'options': options, **extra}
    return {'model': config['served_model'], 'input': texts, 'encoding_format': 'float', 'truncate': False, **extra}


def _count(value):
    # A nonempty input has at least one token: a server that reports 0 does not count tokens.
    return value if isinstance(value, int) and not isinstance(value, bool) and value > 0 else None


def _seconds(nanoseconds):
    ok = isinstance(nanoseconds, (int, float)) and not isinstance(nanoseconds, bool) and nanoseconds >= 0
    return nanoseconds / 1e9 if ok else None


def parse_reply(protocol, reply, expected):
    """(vectors as returned in input order, prompt tokens, backend load seconds, backend total seconds,
    the model name the server reports)."""
    if not isinstance(reply, dict) or reply.get('error'):
        raise RuntimeError('Backend reported an error (body omitted)')
    if protocol == 'ollama':
        vectors = reply.get('embeddings')
        tokens = _count(reply.get('prompt_eval_count'))
        load, total = _seconds(reply.get('load_duration')), _seconds(reply.get('total_duration'))
    else:
        items = reply.get('data')
        if not isinstance(items, list) or any(not isinstance(item, dict) for item in items):
            raise ValueError('Embedding reply has no data list')
        indexes = [item.get('index') for item in items]
        if any(type(i) is not int for i in indexes) or sorted(indexes) != list(range(len(items))):
            raise ValueError('Embedding reply indexes are not 0 to n-1')
        vectors = [item.get('embedding') for item in sorted(items, key=lambda item: item['index'])]
        usage = reply.get('usage')
        tokens, load, total = _count(usage.get('prompt_tokens')) if isinstance(usage, dict) else None, None, None
    if not isinstance(vectors, list) or len(vectors) != expected:
        raise ValueError('Embedding reply does not hold one vector per input')
    name = reply.get('model')
    return vectors, tokens, load, total, name[:200] if isinstance(name, str) and name else None


def _checked(raw, settings):
    vectors, norms = [], []
    for values in raw:
        if not isinstance(values, list) or len(values) != settings['dimensions']:
            raise ValueError('Returned vector length differs from embedding.dimensions')
        vector, norm = unit(values, settings['output_dimensions'])
        vectors.append(vector)
        norms.append(norm)
    return vectors, norms


def embed(config, texts, settings):
    """Embed `texts` in one request. Wall time runs from sending the request to the parsed reply."""
    events = adapters.request_events(config['endpoint'], request_payload(config, texts), 'json',
                                     config['timeout_s'], config.get('api_key_env'))
    start = time.perf_counter()
    try:
        reply = next(events)
    finally:
        events.close()
    elapsed = time.perf_counter() - start
    raw, tokens, load, total, name = parse_reply(config['protocol'], reply, len(texts))
    vectors, norms = _checked(raw, settings)
    return {'vectors': vectors, 'norms': norms, 'prompt_tokens': tokens, 'elapsed_s': elapsed,
            'backend_load_s': load, 'backend_total_s': total, 'reported_model': name}


def fixture_embed(texts, settings):
    """The in-process fixture embedder: no request, no timing, no token count."""
    vectors, norms = _checked([hash_vector(text, settings['dimensions']) for text in texts], settings)
    return {'vectors': vectors, 'norms': norms, 'prompt_tokens': None, 'elapsed_s': None,
            'backend_load_s': None, 'backend_total_s': None, 'reported_model': None}
