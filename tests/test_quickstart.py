import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from llm_eval.orchestration.cli import main
from llm_eval.orchestration.quickstart import PRESETS


ROOT = Path(__file__).resolve().parents[1]


class QuickstartTests(unittest.TestCase):
    def test_publication_guard_rejects_before_setup_or_execution(self):
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()), \
             contextlib.redirect_stderr(io.StringIO()) as errors, \
             patch('llm_eval.orchestration.quickstart.setup_campaign') as setup, \
             patch('llm_eval.orchestration.quickstart.initialize') as initialize:
            path = Path(tmp) / 'campaign.json'
            campaign = json.loads((ROOT / PRESETS['summarization']).read_text(encoding='utf-8'))
            campaign['inventory'] = str(ROOT / 'configs/targets/local.example.json')
            campaign['reporting']['publish'] = {'mode': 'pull-request'}
            path.write_text(json.dumps(campaign), encoding='utf-8')
            with self.assertRaises(SystemExit) as error:
                main(['quickstart', '--campaign', str(path), '--require-no-publish', '--setup', '--run'], ROOT)
            self.assertEqual(error.exception.code, 2)
            self.assertIn('--require-no-publish', errors.getvalue())
            setup.assert_not_called()
            initialize.assert_not_called()

    def test_run_path_needs_execution_and_a_new_file(self):
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stderr(io.StringIO()), \
             patch('llm_eval.orchestration.quickstart.initialize') as initialize:
            path = Path(tmp) / 'run.txt'
            args = ['quickstart', '--run-path-file', str(path)]
            with self.assertRaises(SystemExit) as error:
                main(args, ROOT)
            self.assertEqual(error.exception.code, 2)
            self.assertFalse(path.exists())
            path.write_text('previous run', encoding='utf-8')
            with self.assertRaises(SystemExit) as error:
                main(args + ['--run'], ROOT)
            self.assertEqual(error.exception.code, 2)
            self.assertEqual(path.read_text(encoding='utf-8'), 'previous run')
            initialize.assert_not_called()

    def test_run_path_is_available_before_an_interruption(self):
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            path = Path(tmp) / 'scheduled runs' / 'run.txt'

            def interrupt(directory):
                self.assertEqual(path.read_bytes(), (str(directory) + '\n').encode('utf-8'))
                self.assertTrue((directory / 'campaign.json').is_file())
                raise KeyboardInterrupt

            with patch('llm_eval.orchestration.quickstart.run_campaign', side_effect=interrupt), \
                 self.assertRaises(KeyboardInterrupt):
                main(['quickstart', '--run', '--output', str(Path(tmp) / 'runs with spaces'),
                      '--run-path-file', str(path)], ROOT)
            self.assertTrue(path.is_file())

    def test_competing_launch_cannot_overwrite_the_path_or_start_jobs(self):
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()), \
             contextlib.redirect_stderr(io.StringIO()):
            path = Path(tmp) / 'run.txt'

            def competing_setup(plan):
                path.write_text('other run', encoding='utf-8')
                return 0

            with patch('llm_eval.orchestration.quickstart.setup_campaign', side_effect=competing_setup), \
                 patch('llm_eval.orchestration.quickstart.run_campaign') as run, \
                 self.assertRaises(SystemExit) as error:
                main(['quickstart', '--setup', '--run', '--output', tmp, '--run-path-file', str(path)], ROOT)
            self.assertEqual(error.exception.code, 2)
            self.assertEqual(path.read_text(encoding='utf-8'), 'other run')
            run.assert_not_called()

    def test_each_preset_plans_without_creating_a_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / 'no output yet'
            for preset in PRESETS:
                with self.subTest(preset=preset), contextlib.redirect_stdout(io.StringIO()) as log:
                    self.assertEqual(main(['quickstart', '--preset', preset, '--output', str(output)], ROOT), 0)
                    self.assertIn('Plan only', log.getvalue())
            self.assertFalse(output.exists())

    def test_setup_failure_stops_before_measurement(self):
        with patch('llm_eval.orchestration.quickstart.setup_campaign', return_value=1), \
             patch('llm_eval.orchestration.quickstart.initialize') as initialize, contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(main(['quickstart', '--setup', '--run'], ROOT), 1)
            initialize.assert_not_called()

    def test_failed_local_readiness_preserves_the_exit_code(self):
        with patch('llm_eval.readiness.main', return_value=2) as check, \
             patch('llm_eval.orchestration.quickstart.initialize') as initialize, contextlib.redirect_stdout(io.StringIO()):
            code = main(['quickstart', '--check-ready', '--run', '--hardware-config', 'raider-ubuntu'], ROOT)
            self.assertEqual(code, 2)
            self.assertIn('--check-only', check.call_args.args[0])
            self.assertIn('raider-ubuntu', check.call_args.args[0])
            initialize.assert_not_called()

    def test_receipt_opens_verified_report_markdown(self):
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()) as log:
            self.assertEqual(main(['quickstart', '--run', '--output', tmp], ROOT), 0)
            report = Path(log.getvalue().split('verified report at ')[-1].strip())
            self.assertTrue(report.is_file())
            self.assertEqual(report.name, 'README.md')
            from llm_eval.reporting.publish import inspect_local_report
            report.write_text('modified', encoding='utf-8')
            report_dir = next(p for p in report.parents if p.name == 'report')
            with self.assertRaises(ValueError):
                inspect_local_report(report_dir)

    def test_fixture_run_path_leads_to_a_reviewable_report(self):
        from llm_eval.reporting.publish import publish_report
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            path = Path(tmp) / 'run.txt'
            code = main(['quickstart', '--preset', 'summarization', '--run', '--output', tmp,
                         '--require-no-publish', '--run-path-file', str(path)], ROOT)
            self.assertEqual(code, 0)
            directory = Path(path.read_text(encoding='utf-8').rstrip('\n'))
            self.assertTrue(directory.is_absolute())
            with contextlib.redirect_stdout(io.StringIO()) as log:
                self.assertEqual(main(['status', '--campaign-dir', str(directory)], ROOT), 0)
            status = json.loads(log.getvalue())
            self.assertEqual(status['status'], 'succeeded')
            receipt, = status['reports'].values()
            self.assertEqual(receipt['status'], 'generated')
            self.assertTrue(publish_report(directory / receipt['report'], ROOT, dry_run=True)['dry_run'])
