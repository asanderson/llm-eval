"""Freeze a local copy of FinQA or TAT-QA test data into a financial-analysis suite. Downloads nothing.

    python -m llm_eval.experiments.financial_analysis.prepare --finqa test.json --output DIR --id finqa-test \
        --origin "..." --license "..."
    python -m llm_eval.experiments.financial_analysis.prepare --tatqa tatqa_dataset_test_gold.json --output DIR \
        --id tatqa-test --origin "..." --license "..."

The output directory gets `<id>.json` and `<id>/documents.jsonl`, `<id>/questions.jsonl`. Answer values and text
are printed nowhere; the summary line gives counts only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

from llm_eval.core.contracts import identifier

from .answers import check_gold, kind
from .workload import ITEM_ID, MAX_QUESTION_CHARS, MAX_QUESTIONS, _document, load_suite

UNSAFE = re.compile(r'[^A-Za-z0-9._:-]')
NUMBER = re.compile(r'-?\d+(?:\.\d+)?')
OPERATION = re.compile(r'[a-z_]+\(')
SCALES = {'': None, 'thousand': 1e3, 'million': 1e6, 'billion': 1e9, 'percent': 0.01}


def item_id(value):
    """A suite identifier from a source identifier: unsafe characters become '-'."""
    text = UNSAFE.sub('-', str(value)).strip('-.:_')[:128]
    if not ITEM_ID.fullmatch(text):
        raise ValueError('Cannot derive an identifier from ' + repr(value))
    return text


def _number(value):
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)) and kind(value) == 'number':
        return value
    if isinstance(value, str):
        match = NUMBER.search(value.replace(',', ''))
        if match:
            parsed = float(match.group())
            return parsed if kind(parsed) == 'number' else None
    return None


def _distinct(values):
    result = []
    for value in values:
        if value is not None and all(abs(value - other) > 1e-9 * max(1.0, abs(other)) for other in result):
            result.append(round(value, 6))
    return result[:8]


def finqa_answer(qa):
    """The gold answer of a FinQA question: yes or no, or the executed result plus the published number."""
    executed = qa.get('exe_ans')
    if isinstance(executed, str) and executed.strip().lower() in ('yes', 'no'):
        return {'type': 'boolean', 'value': executed.strip().lower() == 'yes'}
    executed = _number(executed)
    if executed is None:
        raise ValueError('exe_ans is neither yes, no nor a finite number')
    published = qa.get('answer')
    shown = _number(published)
    values = [executed, shown]
    if isinstance(published, str) and published.strip().endswith('%') and shown is not None:
        scaled = executed * 100
        if abs(scaled - shown) <= 0.01 * abs(shown):
            values.append(scaled)
    return {'type': 'number', 'values': _distinct(values)}


def finqa_category(qa, answer):
    if answer['type'] == 'boolean':
        return 'comparison'
    steps = len(OPERATION.findall(str(qa.get('program', ''))))
    return 'one-step' if steps <= 1 else 'two-step' if steps == 2 else 'multi-step'


def from_finqa(records):
    """Documents and questions from FinQA's test.json: one document per record."""
    documents, questions, skipped = [], [], {}
    for record in records:
        try:
            qa = record['qa']
            answer = check_gold(finqa_answer(qa))
            identity = item_id(record['id'])
            document = {'id': identity, 'text_before': list(record.get('pre_text', [])),
                        'table': record['table_ori'], 'text_after': list(record.get('post_text', []))}
            question = {'id': identity, 'document': identity, 'category': finqa_category(qa, answer),
                        'question': qa['question'], 'answer': answer}
            _check(document, question)
        except (AttributeError, KeyError, TypeError, ValueError) as exc:
            reason = type(exc).__name__
            skipped[reason] = skipped.get(reason, 0) + 1
            continue
        documents.append(document)
        questions.append(question)
    return documents, questions, skipped


def tatqa_answer(question):
    answer_type = question.get('answer_type')
    value = question.get('answer')
    if answer_type in ('span', 'multi-span'):
        spans = value if isinstance(value, list) else [value]
        return {'type': 'span', 'values': [str(item) for item in spans]}
    if answer_type in ('arithmetic', 'count'):
        number = _number(value[0] if isinstance(value, list) and len(value) == 1 else value)
        if number is None:
            raise ValueError('A numeric TAT-QA answer is not a finite number')
        scale = SCALES[question.get('scale') or '']
        return {'type': 'number', 'values': _distinct([number, number * scale if scale else None])}
    raise ValueError('Unknown TAT-QA answer type')


def from_tatqa(items):
    """Documents and questions from TAT-QA's gold test file: one document per table with its paragraphs."""
    documents, questions, skipped = [], [], {}
    for item in items:
        try:
            identity = item_id(item['table']['uid'])
            paragraphs = sorted(item.get('paragraphs', []), key=lambda paragraph: paragraph.get('order', 0))
            document = {'id': identity, 'text_before': [], 'table': item['table']['table'],
                        'text_after': [paragraph['text'] for paragraph in paragraphs]}
            _document(document)
        except (AttributeError, KeyError, TypeError, ValueError) as exc:
            reason = type(exc).__name__
            lost = len(item.get('questions', [])) if isinstance(item, dict) else 1
            skipped[reason] = skipped.get(reason, 0) + lost
            continue
        kept = 0
        for question in item.get('questions', []):
            try:
                answer = check_gold(tatqa_answer(question))
                row = {'id': item_id(question['uid']), 'document': identity,
                       'category': identifier(question['answer_type']), 'question': question['question'],
                       'answer': answer}
                _check(document, row)
            except (AttributeError, KeyError, TypeError, ValueError) as exc:
                reason = type(exc).__name__
                skipped[reason] = skipped.get(reason, 0) + 1
                continue
            questions.append(row)
            kept += 1
        if kept:
            documents.append(document)
    return documents, questions, skipped


def _check(document, question):
    """The checks load_suite makes on one document and one question, so that one bad record is skipped alone."""
    _document(document)
    identifier(question['category'])
    if (not isinstance(question['question'], str) or not question['question'].strip()
            or len(question['question']) > MAX_QUESTION_CHARS):
        raise ValueError('question must be nonempty text of at most ' + str(MAX_QUESTION_CHARS) + ' characters')


def _lines(rows):
    return ''.join(json.dumps(row, ensure_ascii=False, separators=(', ', ': ')) + '\n' for row in rows).encode('utf-8')


def write_suite(output, suite_id, origin, license_text, documents, questions):
    """Write `<id>.json` and its two record files, then load the result to prove it is a valid suite."""
    identifier(suite_id)
    if not questions:
        raise ValueError('No question could be converted')
    if len(questions) > MAX_QUESTIONS:
        raise ValueError(f'A suite holds at most {MAX_QUESTIONS} questions; split the source first')
    seen = set()
    unique = []
    for document in documents:
        if document['id'] not in seen:
            seen.add(document['id'])
            unique.append(document)
    output = Path(output)
    folder = output / suite_id
    folder.mkdir(parents=True, exist_ok=True)
    files = {'documents': _lines(unique), 'questions': _lines(questions)}
    suite = {'schema_version': 1, 'id': suite_id, 'origin': origin, 'license': license_text}
    for name, data in files.items():
        (folder / f'{name}.jsonl').write_bytes(data)
        suite[name] = {'file': f'{suite_id}/{name}.jsonl', 'sha256': hashlib.sha256(data).hexdigest()}
    path = output / f'{suite_id}.json'
    path.write_bytes((json.dumps(suite, indent=2, ensure_ascii=False) + '\n').encode('utf-8'))
    return path, load_suite(path)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument('--finqa', type=Path, help="FinQA's test.json")
    source.add_argument('--tatqa', type=Path, help="TAT-QA's tatqa_dataset_test_gold.json")
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--id', required=True)
    parser.add_argument('--origin', required=True, help='Where the copy came from: URL, commit or release, date')
    parser.add_argument('--license', required=True, help="The source's licence, as its owners state it")
    args = parser.parse_args(argv)
    path = args.finqa or args.tatqa
    records = json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(records, list):
        parser.error('The source file must hold a JSON list')
    documents, questions, skipped = (from_finqa if args.finqa else from_tatqa)(records)
    suite_path, suite = write_suite(args.output, args.id, args.origin, args.license, documents, questions)
    types = {}
    for task in suite['tasks']:
        types[task['answer']['type']] = types.get(task['answer']['type'], 0) + 1
    print(json.dumps({'suite': str(suite_path), 'questions': len(suite['tasks']), 'documents': suite['documents'],
                      'answer_types': dict(sorted(types.items())), 'skipped': dict(sorted(skipped.items()))}))
    return 0


if __name__ == '__main__':
    sys.exit(main())
