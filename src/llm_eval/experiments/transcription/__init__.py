"""Local speech transcription; optional ASR dependencies stay in subprocess wrappers."""
from .suite import input_files, validate
from .runtime import execute
from .reporting import report_supplement

MANIFEST = {'id': 'transcription', 'version': 1, 'modes': ['transcribe'],
            'description': 'Local audio/video transcription: edit counts, corpus WER/CER, duration and real-time factor'}
GENERIC_RANKING = False


def host_requirements(parameters, mode):
    return {'gpu': parameters.get('require_gpu', parameters['adapter']['device'] != 'cpu')}


def setup_platforms(parameters, mode):
    # Optional ASR environments and already-running local Ollama servers are prepared explicitly.
    return []
