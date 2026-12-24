"""The reply contract of entity extraction and how predicted mentions are matched; pure functions, no I/O."""
from __future__ import annotations

from collections import Counter
import json


def _pairs(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError('Duplicate JSON key')
        result[key] = value
    return result


def _constant(value):
    raise ValueError('Non-finite JSON constant')


def mention(text):
    """A mention as it is compared: surrounding whitespace removed and inner whitespace collapsed; case is kept."""
    return ' '.join(str(text).split())


def parse_response(text):
    """The (mention, type) pairs of a reply that is exactly one JSON object {"entities": [{"text", "type"}, ...]}."""
    response = json.loads(text, object_pairs_hook=_pairs, parse_constant=_constant)
    if not isinstance(response, dict) or set(response) != {'entities'} or not isinstance(response['entities'], list):
        raise ValueError('Expected one JSON object with exactly the key "entities" holding a list')
    pairs = []
    for item in response['entities']:
        if not isinstance(item, dict) or set(item) != {'text', 'type'}:
            raise ValueError('Each entity has exactly the keys "text" and "type"')
        if not isinstance(item['text'], str) or not mention(item['text']) or not isinstance(item['type'], str):
            raise ValueError('An entity needs nonempty text and a string type')
        pairs.append((mention(item['text']), item['type']))
    return pairs


def occurrences(source, text):
    """How many times a mention occurs in a source text, without overlaps, after whitespace collapsing."""
    return mention(source).count(mention(text)) if mention(text) else 0


def match(predicted, gold, types, source):
    """Counts of one text: strict (mention, type) matches as multisets, mention-only matches, and per-type counts."""
    known = [pair for pair in predicted if pair[1] in types]
    expected, found = Counter(gold), Counter(predicted)
    hits = expected & found
    text_hits = Counter(text for text, _ in gold) & Counter(text for text, _ in predicted)
    by_type = []      # a list, not a dictionary by type: the report removes every key named like a private field, such as `host`
    for name in types:
        true_positive = sum(count for (_, kind), count in hits.items() if kind == name)
        by_type.append({'type': name, 'tp': true_positive,
                        'fp': sum(1 for _, kind in known if kind == name) - true_positive,
                        'fn': sum(1 for _, kind in gold if kind == name) - true_positive})
    true_positive = sum(hits.values())
    return {'gold_mentions': len(gold), 'predicted_mentions': len(predicted), 'true_positives': true_positive,
            'false_positives': len(predicted) - true_positive, 'false_negatives': len(gold) - true_positive,
            'text_true_positives': sum(text_hits.values()),
            'text_false_positives': len(predicted) - sum(text_hits.values()),
            'text_false_negatives': len(gold) - sum(text_hits.values()),
            'unknown_type_mentions': len(predicted) - len(known),
            'unsupported_mentions': sum(1 for text, _ in predicted if not occurrences(source, text)),
            'by_type': by_type, 'exact_match': expected == found}
