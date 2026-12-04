import json
import tempfile
import unittest
from pathlib import Path

from llm_eval.reporting import task_scores
from llm_eval.reporting.evidence import Evidence


class TaskScoreTests(unittest.TestCase):
    def test_audio_uses_pooled_counts_and_never_adds_category_rows(self):
        row = {'job_id': 'a', 'category': None, 'corpus': {'words': {'errors': 10, 'reference': 227, 'rate': 10/227}},
               'quality_tasks': 9, 'planned_tasks': 9, 'timing': {'rtf': 1.054}}
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            (p / 'transcription-summary.json').write_text(json.dumps({'cohorts': [row, {**row, 'category': 'read'}]}))
            scores = task_scores.read_scores(p, 'transcription')
        self.assertEqual(scores['a'], [row])
        self.assertEqual(task_scores.describe('transcription', row), 'WER 4.41% (10/227 words), 9/9 clips scored, RTF 1.054')

    def test_absent_supplement_unknown_and_zero_are_distinct(self):
        self.assertEqual(task_scores.headline({'experiment': 'visual-analysis'}), 'task score not published')
        self.assertIn('exact task 0.00%', task_scores.describe('visual-analysis', {'task_accuracy': 0, 'unique_tasks': 5}))
        self.assertIn('macro-F1 unavailable', task_scores.describe('categorization', {}))
        self.assertIn('0/4 proxy passes', task_scores.describe('summarization', {'proxy_checks_passed': 0, 'distinct_tasks': 4}))

    def test_warmup_failure_does_not_reduce_measured_coverage(self):
        e = Evidence()
        for warm, status in [(True, 'invalid'), (False, 'ok')]:
            e.read({'record_type': 'request', 'data': {'warmup': warm, 'status': status, 'task_id': 'only'}})
        observed = e.measured()
        self.assertEqual((observed['warmup_failures'], observed['completed'], observed['observations']), (1, 1, 1))

    def test_speech_comparison_requires_matching_sources_and_full_coverage(self):
        row = {'planned_tasks': 1, 'quality_tasks': 1, 'normalization': 'v1', 'successful_requests': 1, 'planned_requests': 1}
        job = {'status': 'succeeded', 'synthetic': False, 'task_scores': [row], 'observation': {'suites': {'all': ['s']}}}
        request = {'task_id': '1', 'media_sha256': 'm', 'reference_sha256': 'r', 'repetition': 0, 'status': 'ok'}
        key = task_scores.audio_workload(job, [request])
        self.assertIsNotNone(key)
        self.assertNotEqual(key, task_scores.audio_workload(job, [{**request, 'reference_sha256': 'different'}]))
        self.assertIsNone(task_scores.audio_workload(job, [request, request]))
        self.assertIsNone(task_scores.audio_workload(job, [{**request, 'status': 'failed'}]))
