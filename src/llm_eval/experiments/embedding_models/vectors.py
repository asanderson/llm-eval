"""Vector checks, cosine ranking and the deterministic fixture embedder."""
from array import array
import hashlib
import math
import operator
import re

FIXTURE_DIMENSIONS = 256
_WORD = re.compile(r'[a-z0-9]+')


def unit(values, output_dimensions=None):
    """(unit vector, L2 norm as returned) of one embedding. `output_dimensions` keeps the leading values only
    (Matryoshka truncation) before the vector is scaled to unit length; the norm describes the full reply."""
    if not isinstance(values, list) or not values:
        raise ValueError('Embedding must be a nonempty list of numbers')
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in values):
        raise ValueError('Embedding values must be numbers')
    try:
        numbers = [float(v) for v in values]
    except OverflowError as exc:
        raise ValueError('Embedding values must be finite') from exc
    if not all(map(math.isfinite, numbers)):
        raise ValueError('Embedding values must be finite')
    kept = numbers[:output_dimensions] if output_dimensions else numbers
    length = math.sqrt(math.fsum(v * v for v in kept))
    if length == 0 or not math.isfinite(length):
        raise ValueError('Embedding has no usable length')
    return array('d', (v / length for v in kept)), math.sqrt(math.fsum(v * v for v in numbers))


def dot(a, b):
    """Dot product with exactly rounded summation: the same float on every supported Python version."""
    return math.fsum(map(operator.mul, a, b))


def tie_order(ids):
    """Passage positions in the order equal scores are ranked: larger id first, as trec_eval breaks ties."""
    return sorted(range(len(ids)), key=ids.__getitem__, reverse=True)


def ranking(query, vectors, order):
    """(positions best first, scores by position) for unit vectors. `order` comes from `tie_order`."""
    scores = [dot(query, vector) for vector in vectors]
    return sorted(order, key=scores.__getitem__, reverse=True), scores


def hash_vector(text, dimensions=FIXTURE_DIMENSIONS):
    """Signed bag-of-words buckets for fixtures. It measures no model: equal words give equal vectors everywhere."""
    vector = [0.0] * dimensions
    for word in _WORD.findall(text.lower()):
        value = int.from_bytes(hashlib.sha256(word.encode('utf-8')).digest()[:8], 'big')
        vector[value % dimensions] += 1.0 if value >> 63 else -1.0
    return vector
