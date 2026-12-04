import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from llm_eval.orchestration.cli import main
from llm_eval.orchestration.quickstart import PRESETS


ROOT = Path(__file__).resolve().parents[1]


class QuickstartTests(unittest.TestCase):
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
