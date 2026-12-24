"""Paired comparison of two tool-use jobs from their report summaries."""
import contextlib
import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def script():
    """scripts/tool_use_compare.py as a module: it is a script, not part of the package."""
    spec = importlib.util.spec_from_file_location('tool_use_compare', ROOT / 'scripts/tool_use_compare.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def summary(job_id, passed, suite='a' * 64, rate=True, kind='evaluate'):
    outcomes = [{'task_id': f't{index}', 'scenario': f'S{index // 2}', 'first_passed': bool(value)}
                for index, value in enumerate(passed)]
    return {'metric_version': 1, 'jobs': [{
        'job_id': job_id, 'kind': kind, 'harness': 'llama.cpp', 'model': job_id, 'suite_sha256': suite,
        'pass_rate': sum(passed) / len(passed) if rate else None, 'task_outcomes': outcomes}]}


class CompareTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)

    def files(self, reference, candidate):
        paths = []
        for name, data in (('reference.json', reference), ('candidate.json', candidate)):
            (self.dir / name).write_text(json.dumps(data), encoding='utf-8')
            paths.append(str(self.dir / name))
        return paths

    def run_main(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            code = script().main(list(argv))
        return code, out.getvalue()

    def test_exact_mcnemar_uses_the_discordant_tasks_only(self):
        compare = script()
        self.assertEqual(compare.mcnemar(0, 0), 1.0)
        self.assertEqual(compare.mcnemar(1, 3), 0.625)
        self.assertEqual(compare.mcnemar(0, 6), 2 / 64)

    def test_scenarios_are_the_resampled_sources(self):
        paths = self.files(summary('ref', [1, 1, 1, 0, 0, 0]), summary('cand', [1, 1, 0, 1, 1, 1]))
        study = self.dir / 'study.json'
        code, text = self.run_main(*paths, '--max-quality-loss', '0.1', '--minimum-sources', '3',
                                   '--study', str(study))
        self.assertEqual(code, 0)
        result = json.loads(text)
        self.assertEqual((result['tasks'], result['only_reference_passed'], result['only_candidate_passed'],
                          result['mcnemar_exact_p']), (6, 1, 3, 0.625))
        self.assertEqual(result['comparison']['sources'], 3)
        self.assertAlmostEqual(result['comparison']['candidate_minus_reference'], 2 / 6)
        written = json.loads(study.read_text(encoding='utf-8'))
        self.assertEqual((written['direction'], written['max_quality_loss'], written['minimum_sources']),
                         ('higher', 0.1, 3))
        self.assertEqual(written['items'][2], {'id': 't2', 'source': 'S1', 'reference': 1, 'candidate': 0,
                                               'denominator': 1})

    def test_jobs_that_cannot_be_paired_are_refused(self):
        good = summary('ref', [1, 0])
        for name, other in (('another suite', summary('cand', [1, 0], suite='b' * 64)),
                            ('incomplete', summary('cand', [1, 0], rate=False)),
                            ('protocol job', summary('cand', [1, 0], kind='conformance')),
                            ('other tasks', summary('cand', [1, 0, 1]))):
            with self.subTest(name):
                code, _ = self.run_main(*self.files(good, other), '--max-quality-loss', '0.1')
                self.assertEqual(code, 2)

    def test_a_summary_with_several_jobs_needs_the_job_named(self):
        both = summary('ref', [1, 0])
        both['jobs'] += summary('cand', [1, 1])['jobs']
        paths = self.files(both, both)
        self.assertEqual(self.run_main(*paths, '--max-quality-loss', '0.1')[0], 2)
        code, text = self.run_main(*paths, '--max-quality-loss', '0.1', '--minimum-sources', '2',
                                   '--reference-job', 'ref', '--candidate-job', 'cand')
        self.assertEqual((code, json.loads(text)['only_candidate_passed']), (0, 1))


if __name__ == '__main__':
    unittest.main()
