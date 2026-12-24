"""The answer contract of a report question and how an answer is matched; pure functions, no I/O."""
from __future__ import annotations

from collections import Counter
from itertools import permutations
import json
import math
import re

ANSWER_TYPES = ('number', 'boolean', 'span', 'none')
# A number matches a gold value within 1 % of it; a gold value of 0 accepts answers within 0.005 of 0.
RELATIVE_TOLERANCE = 0.01
ZERO_TOLERANCE = 0.005
MAX_ALIGNED_SPANS = 7
THOUSANDS = re.compile(r'(?<=\d),(?=\d{3}(?:\D|$))')
# What stands beside a number without changing it: a currency sign before it (also US$ and the like), a percent sign after it.
CURRENCY = re.compile(r'(?:(?:\b[a-z]{1,2})?\$|[€£¥])(?=\s*[-(]?\s*\.?\d)')
PERCENT = re.compile(r'(?<=\d)\s*(?:%|per\s?cent\b)')
NUMBER = re.compile(r'(\W*?)(\d+(?:\.\d+)?|\.\d+)(\W*)')
EDGES = re.compile(r'^[\W_]+|[\W_]+$')
PLAIN = str.maketrans('‘’“”‐‑–—−', "''\"\"-----")      # typographic quotes, dashes and the minus sign


def _pairs(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError('Duplicate JSON key')
        result[key] = value
    return result


def _constant(value):
    raise ValueError('Non-finite JSON constant')


def parse_response(text):
    """The value of "answer" in a reply that is exactly one JSON object with "answer" and, optionally, "steps" (text or null)."""
    response = json.loads(text, object_pairs_hook=_pairs, parse_constant=_constant)
    if not isinstance(response, dict) or 'answer' not in response or set(response) - {'answer', 'steps'}:
        raise ValueError('Expected one JSON object with "answer" and optionally "steps"')
    if response.get('steps') is not None and not isinstance(response['steps'], str):
        raise ValueError('steps must be a string or null')
    return response['answer']


def _finite(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(value)
    except OverflowError:
        return False


def kind(value):
    """The JSON kind of an answer: null, boolean, number, text, list or other."""
    if value is None:
        return 'null'
    if isinstance(value, bool):
        return 'boolean'
    if isinstance(value, (int, float)):
        return 'number' if _finite(value) else 'other'
    if isinstance(value, str):
        return 'text'
    if isinstance(value, list) and value and all(isinstance(item, str) or _finite(item) for item in value):
        return 'list'
    return 'other'


def number_matches(value, accepted):
    """True when a JSON number is within the tolerance of one of the accepted gold values."""
    if kind(value) != 'number':
        return False
    for gold in accepted:
        if gold == 0:
            if abs(value) <= ZERO_TOLERANCE:
                return True
        elif abs(value - gold) <= RELATIVE_TOLERANCE * abs(gold):
            return True
    return False


def span_tokens(text):
    """Lowercase tokens without surrounding punctuation or articles; numbers in one canonical form, without currency and
    percent signs. A number keeps its sign, and one in parentheses is negative, as in accounts: (2,088) is -2088."""
    tokens = []
    for token in PERCENT.sub('', CURRENCY.sub('', THOUSANDS.sub('', str(text).lower().translate(PLAIN)))).split():
        number = NUMBER.fullmatch(token)
        if number:
            before, digits, after = number.groups()
            negative = '-' in before or ('(' in before and ')' in after)
            tokens.append(str((-float(digits) if negative else float(digits)) + 0.0))      # + 0.0: no "-0.0"
            continue
        token = EDGES.sub('', token)
        if token and token not in ('a', 'an', 'the'):
            tokens.append(token)
    return tokens


def _spans(value):
    """The token lists of an answer's spans, each only once: a text answer is a set."""
    items = [value] if isinstance(value, (str, int, float)) and not isinstance(value, bool) else value
    return [list(tokens) for tokens in dict.fromkeys(tuple(span_tokens(item)) for item in items)]


def _bag_f1(predicted, gold):
    if not predicted and not gold:
        return 1.0
    same = sum((Counter(predicted) & Counter(gold)).values())
    if not same:
        return 0.0
    precision, recall = same / len(predicted), same / len(gold)
    return 2 * precision * recall / (precision + recall)


def _readings(gold):
    """The gold spans as printed, and without their parentheses: a table prints a loss as (2,088), and a question such as
    "How much was the loss?" already names the direction, so 2088 answers it as well as -2088."""
    return [_spans(gold), _spans([item.replace('(', ' ').replace(')', ' ') for item in gold])]


def span_f1(value, gold):
    """Token F1 of predicted against gold spans, each span paired with at most one other so that the sum is largest
    (exhaustively up to seven spans, greedily beyond), divided by the larger number of spans. The better reading counts."""
    return max(_aligned_f1(_spans(value), expected) for expected in _readings(gold))


def _aligned_f1(predicted, expected):
    size = max(len(predicted), len(expected))
    predicted += [[]] * (size - len(predicted))
    expected += [[]] * (size - len(expected))
    scores = [[_bag_f1(p, g) if p or g else 0.0 for g in expected] for p in predicted]
    if size <= MAX_ALIGNED_SPANS:
        best = max(sum(scores[i][order[i]] for i in range(size)) for order in permutations(range(size)))
    else:
        best, free = 0.0, set(range(size))
        for row in scores:
            choice = max(free, key=lambda column: row[column])
            best += row[choice]
            free.discard(choice)
    return best / size


def span_matches(value, gold):
    """True when the predicted spans, normalized, are the same set as the gold spans."""
    predicted = {' '.join(tokens) for tokens in _spans(value)}
    return any(predicted == {' '.join(tokens) for tokens in expected} for expected in _readings(gold))


def check_gold(answer):
    """Validate one gold answer of a suite and return it unchanged."""
    if not isinstance(answer, dict) or answer.get('type') not in ANSWER_TYPES:
        raise ValueError('answer.type must be one of ' + ', '.join(ANSWER_TYPES))
    allowed = {'number': {'type', 'values'}, 'boolean': {'type', 'value'}, 'span': {'type', 'values'},
               'none': {'type'}}[answer['type']]
    if set(answer) != allowed:
        raise ValueError(f'A {answer["type"]} answer has exactly the fields ' + ', '.join(sorted(allowed)))
    if answer['type'] == 'number':
        values = answer['values']
        if (not isinstance(values, list) or not 1 <= len(values) <= 8
                or any(kind(item) != 'number' for item in values)):
            raise ValueError('A number answer needs one to eight finite numbers')
    elif answer['type'] == 'boolean' and type(answer['value']) is not bool:
        raise ValueError('A boolean answer needs a true or false value')
    elif answer['type'] == 'span':
        values = answer['values']
        if (not isinstance(values, list) or not 1 <= len(values) <= 20
                or any(not isinstance(item, str) or not span_tokens(item) for item in values)):
            raise ValueError('A span answer needs one to twenty spans with words or numbers')
    return answer


def judge(value, gold):
    """Correctness of a parsed answer against a gold answer, and the token F1 of a span answer."""
    if gold['type'] == 'number':
        return number_matches(value, gold['values']), None
    if gold['type'] == 'boolean':
        return type(value) is bool and value == gold['value'], None
    if gold['type'] == 'none':
        return value is None, None
    if kind(value) not in ('text', 'list', 'number'):
        return False, 0.0
    return span_matches(value, gold['values']), span_f1(value, gold['values'])
