"""The report of the Windows host's memory counters beside the paging attestation of code-generation jobs."""
import contextlib
import datetime
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
START = datetime.datetime(2026, 12, 20, 10, 0, 0, tzinfo=datetime.timezone.utc)


def script():
    spec = importlib.util.spec_from_file_location('code_generation_host_paging', ROOT / 'scripts/code_generation_host_paging.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class HostPagingTests(unittest.TestCase):
    def setUp(self):
        self.tool = script()
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)

    def log(self, name='windows-host-memory.csv', seconds=range(0, 601, 2), free_gib=20.0, pagefile=lambda second: 1000, columns=None):
        """A log as the logger's Export-Csv writes it: a quoted header, times with seven decimals and a Z."""
        columns = columns or ('utc', *self.tool.COLUMNS)
        lines = [','.join(f'"{column}"' for column in columns)]
        for second in seconds:
            when = (START + datetime.timedelta(seconds=second)).strftime('%Y-%m-%dT%H:%M:%S') + '.1234567Z'
            free = free_gib(second) if callable(free_gib) else free_gib
            row = {'utc': when, 'visible_total_kib': 66479000, 'free_physical_kib': int(free * 2 ** 20), 'pages_input_per_s': 3,
                   'pages_output_per_s': 0, 'pagefile_used_mb': pagefile(second)}
            lines.append(','.join(f'"{row[column]}"' for column in columns))
        path = self.dir / name
        path.write_text('\r\n'.join(lines) + '\r\n', encoding='utf-8')
        return path

    def campaign(self, name='campaign-20261220T100000Z-1a2b3c4d', paging='none', run_read=0.4, begin=10, end=590, case='llamacpp-xlarge-m-q4_k_m',
                 tier='xlarge', swap='unknown', finished='utc'):
        folder = self.dir / name / 'experiments/code-code-generation-1/jobs/job-1/attempt-1'
        folder.mkdir(parents=True)
        (folder / 'job.json').write_text(json.dumps({
            'job_id': 'job-1', 'experiment_id': 'code-generation', 'mode': 'generate', 'case_id': case,
            'parameters': {'identity': {'harness': 'llama.cpp', 'model': 'm-q4_k_m'}, 'placement': {'tier': tier}}}), encoding='utf-8')
        placement = {'record': 'placement', 'tier': tier, 'verdict': {'none': 'offloaded_resident', 'observed': 'offloaded_paging'}.get(paging, 'offloaded_unknown'),
                     'host_paging': paging or 'unknown', 'host_paging_basis': 'operator_attestation' if paging else None,
                     'sampled_swap_activity': swap, 'weight_gib': 34.75, 'disk_read_load_gib': 1.5, 'disk_read_run_gib': run_read}
        clock = (START + datetime.timedelta(seconds=end)).timestamp()
        (folder / 'result.json').write_text(json.dumps({'status': 'succeeded', 'placement': placement,
                                                        **({'finished_unix': clock} if finished == 'result' else {})}), encoding='utf-8')
        stamp = lambda second: (START + datetime.timedelta(seconds=second)).isoformat()      # noqa: E731
        ended = {'utc': {'finished_utc': stamp(end)}, 'unix': {'finished_unix': clock}}.get(finished, {})
        journal = {'jobs': {'job-1': {'status': 'succeeded', 'attempts': [
            {'attempt_id': 'attempt-1', 'status': 'succeeded', 'started_utc': stamp(begin), **ended,
             'output': 'experiments\\code-code-generation-1\\jobs\\job-1\\attempt-1'}]},
            'job-2': {'status': 'planned', 'attempts': []}}}
        (self.dir / name / 'campaign.json').write_text(json.dumps(journal), encoding='utf-8')
        return self.dir / name

    def report(self, *arguments):
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            status = self.tool.main([str(argument) for argument in arguments])
        return status, said.getvalue()

    def rows(self, log, *campaigns, extra=()):
        out = self.dir / 'report.json'
        status, _ = self.report('--log', log, '--campaigns', *campaigns, '--json', out, *extra)
        return status, json.loads(out.read_text(encoding='utf-8'))['jobs']

    def test_times_of_the_journal_and_of_the_logger_are_read_as_utc(self):
        moment = self.tool.moment
        self.assertEqual(moment('2026-12-20T10:15:00.1234567Z'), moment('2026-12-20T10:15:00.123456+00:00'))
        self.assertEqual(moment('2026-12-20T11:15:00+01:00'), moment('2026-12-20T10:15:00Z'))
        for bad in (None, '', 'yesterday', '2026-12-20 10:15:00', '2026-12-20T10:15:00'):
            self.assertIsNone(moment(bad))

    def test_an_attestation_of_no_paging_is_borne_out_by_a_quiet_host(self):
        status, text = self.report('--log', self.log(), '--campaigns', self.campaign())
        self.assertEqual(status, 0)
        self.assertIn('1a2b3c4d | llamacpp-xlarge-m-q4_k_m | offloaded_resident | none | none | unknown | yes | 20.0 | 43.4 | 1000 -> 1000', text)
        self.assertIn('1 xlarge jobs; 0 with an attestation that the counters do not bear out; 0 jobs of other tiers left out', text)
        self.assertIn('none = both counters read no more than 30 s apart, at least 2 GiB available throughout', text)
        self.assertIn('no evidence = no sample inside the attempt, or samples more than 30 s apart', text)

    def test_a_page_file_that_grew_or_weights_read_again_contradict_it(self):
        grew = self.log(pagefile=lambda second: 1000 + second)      # 578 MB more between the first and the last sample of the attempt
        status, rows = self.rows(grew, self.campaign())
        self.assertEqual((status, rows[0]['host_showed'], rows[0]['attestation_borne_out'], rows[0]['pagefile_growth_mb']), (1, 'paging', False, 578.0))
        status, rows = self.rows(grew, self.campaign('campaign-x-0b0b0b0b', paging='observed'))
        self.assertEqual((status, rows[0]['host_showed'], rows[0]['attestation_borne_out']), (0, 'paging', True))
        status, rows = self.rows(self.log(), self.campaign('campaign-x-0c0c0c0c', run_read=40.0))      # more than the 34.75 GiB of weights
        self.assertEqual((status, rows[0]['host_showed'], rows[0]['attestation_borne_out']), (1, 'paging', False))
        status, rows = self.rows(self.log(), self.campaign('campaign-x-0d0d0d0d', paging='observed'))      # attested paging on a quiet host
        self.assertEqual((status, rows[0]['host_showed'], rows[0]['attestation_borne_out']), (1, 'none', False))

    def test_low_memory_gaps_and_missing_counters_never_count_as_no_paging(self):
        campaign = self.campaign()
        low = self.log('low.csv', free_gib=lambda second: 1.5 if second == 300 else 20.0)
        gap = self.log('gap.csv', seconds=[*range(0, 200, 2), *range(300, 601, 2)])
        early = self.log('early.csv', seconds=range(0, 9, 2))
        plain = self.log('plain.csv', columns=('utc', 'visible_total_kib', 'free_physical_kib', 'pages_input_per_s', 'pages_output_per_s'))
        for log, shown in ((low, 'unclear'), (gap, 'no evidence'), (early, 'no evidence'), (plain, 'unclear')):
            with self.subTest(log=log.name):
                status, rows = self.rows(log, campaign)
                self.assertEqual((status, rows[0]['host_showed'], rows[0]['attestation_borne_out']), (1, shown, False))
        status, rows = self.rows(low, campaign, extra=('--available-gib', '1'))      # the floor is the operator's to set, and it is printed
        self.assertEqual((status, rows[0]['host_showed'], round(rows[0]['available_gib_min'], 1)), (0, 'none', 1.5))
        out = self.dir / 'both.json'
        self.report('--log', early, self.log('late.csv', seconds=range(100, 601, 2)), '--campaigns', campaign, '--json', out)
        both = json.loads(out.read_text(encoding='utf-8'))['jobs'][0]      # several files are one log
        self.assertEqual((both['samples'], both['host_showed'], both['longest_gap_s'] > 30), (245, 'no evidence', True))

    def test_a_job_without_an_attestation_is_reported_and_fails_nothing(self):
        status, text = self.report('--log', self.log(), '--campaigns', self.campaign(paging=None), self.campaign('campaign-y-0e0e0e0e'))
        self.assertEqual(status, 0)
        self.assertIn('| offloaded_unknown | n/a | none | unknown | nothing attested |', text)
        self.assertIn('2 xlarge jobs; 0 with', text)

    def test_a_counter_that_is_read_only_now_and_then_never_counts_as_no_paging(self):
        """The logger asks for the page file with errors silenced, so a cell can be empty in most samples."""
        status, rows = self.rows(self.log(pagefile=lambda second: 1000 if second < 20 or second > 580 else ''), self.campaign())
        self.assertEqual((status, rows[0]['host_showed'], rows[0]['samples'], rows[0]['longest_gap_s'] < 30,
                          rows[0]['longest_gap_of_both_counters_s'] > 30), (1, 'unclear', 290, True, True))

    def test_only_xlarge_jobs_are_judged(self):
        """A 2xlarge run reads its weights again by design, and no verdict of the tiers in VRAM rests on paging."""
        disk = self.campaign('campaign-z-0f0f0f0f', run_read=120.0, tier='2xlarge', case='llamacpp-2xlarge-m-q3')
        status, text = self.report('--log', self.log(), '--campaigns', disk, self.campaign())
        self.assertEqual(status, 0)
        self.assertNotIn('llamacpp-2xlarge-m-q3', text)
        self.assertIn('1 xlarge jobs; 0 with an attestation that the counters do not bear out; 1 jobs of other tiers left out', text)

    def test_the_end_of_an_attempt_is_also_read_from_its_clock_time(self):
        for index, finished in enumerate(('unix', 'result')):      # an attempt reconciled on resume has no finished_utc in the journal
            with self.subTest(finished=finished):
                status, rows = self.rows(self.log(), self.campaign(f'campaign-r-0a0a0a0{index}', finished=finished))
                self.assertEqual((status, rows[0]['host_showed'], rows[0]['samples']), (0, 'none', 290))
        status, rows = self.rows(self.log(), self.campaign('campaign-r-0a0a0a09', finished=None))
        self.assertEqual((status, rows[0]['host_showed'], rows[0]['samples']), (1, 'no evidence', 0))

    def test_swap_that_the_job_itself_sampled_contradicts_an_attestation_of_none(self):
        """Under WSL2 the job samples the swap of the guest: a quiet Windows host does not make that run resident."""
        status, text = self.report('--log', self.log(), '--campaigns', self.campaign(swap='observed'))
        self.assertEqual(status, 1)
        self.assertIn('| none | none | observed | NO |', text)
        status, _ = self.report('--log', self.log(), '--campaigns', self.campaign('campaign-s-0b0b0b0c', swap='none_detected'))
        self.assertEqual(status, 0)

    def test_a_directory_that_is_no_campaign_is_refused(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as stopped:
            self.tool.main(['--log', str(self.log()), '--campaigns', str(self.dir)])
        self.assertEqual(stopped.exception.code, 2)


if __name__ == '__main__':
    unittest.main()
