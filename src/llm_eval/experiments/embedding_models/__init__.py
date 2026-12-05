"""Retrieval quality and speed of local embedding models behind Ollama or OpenAI-compatible servers."""
from .reporting import report_supplement
from .runtime import execute
from .settings import validate_settings
from .workload import load_suite

MANIFEST = {'id': 'embedding-models', 'version': 1, 'modes': ['retrieval'],
            'description': 'Embedding retrieval: nDCG@10, recall and MRR on frozen passages, indexing throughput and query latency'}
GENERIC_RANKING = False


def validate(case, root, mode='retrieval'):
    if mode not in MANIFEST['modes']:
        raise ValueError('Unsupported embedding mode')
    validate_settings(case)
    load_suite(case['suite'])
    return None


def input_files(case, root, mode):
    return load_suite(case['suite'])['files']


def setup_platforms(case, mode):
    return [] if case.get('synthetic') else [case['config']['platform']]


def host_requirements(parameters, mode):
    return {'gpu': parameters.get('require_gpu', True)}
