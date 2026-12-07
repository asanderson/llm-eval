import unittest
from unittest.mock import patch

from llm_eval import telemetry

GPU = 'NVIDIA GeForce RTX 5090 Laptop GPU'


def snapshot(*rows):
    """`gpu_snapshot()` over the given nvidia-smi CSV rows, without reading a real GPU."""
    with patch('llm_eval.telemetry.command', return_value='\n'.join(rows)):
        return telemetry.gpu_snapshot()


class GpuSnapshotTests(unittest.TestCase):
    def test_a_row_becomes_named_numbers(self):
        self.assertEqual(snapshot(f'0, {GPU}, 591.44, 24463, 1479, 3, 18.52, 45, 210'), [{
            'index': '0', 'name': GPU, 'driver_version': '591.44', 'total_mib': 24463.0, 'used_mib': 1479.0,
            'utilization_pct': 3.0, 'power_w': 18.52, 'temperature_c': 45.0, 'sm_clock_mhz': 210.0}])

    def test_use_above_the_total_is_unknown_and_kept_as_reported(self):
        # Read on Windows while LM Studio held a Nemotron model: just under 2**64 bytes, as from an unsigned underflow.
        row, = snapshot(f'0, {GPU}, 591.44, 24463, 17592181874386, 97, 120.5, 70, 2400')
        self.assertEqual((row['used_mib'], row['used_mib_reported']), (None, 17592181874386.0))
        self.assertEqual((row['total_mib'], row['utilization_pct'], row['power_w']), (24463.0, 97.0, 120.5))      # the rest stays

    def test_negative_use_is_unknown_and_kept_as_reported(self):
        for total in ('24463', '[N/A]'):
            with self.subTest(total=total):
                row, = snapshot(f'0, {GPU}, 591.44, {total}, -1, 0, 18.5, 45, 210')
                self.assertEqual((row['used_mib'], row['used_mib_reported']), (None, -1.0))

    def test_use_from_zero_up_to_the_total_is_kept(self):
        for used in (0.0, 1.5, 24463.0):
            with self.subTest(used=used):
                row, = snapshot(f'0, {GPU}, 591.44, 24463, {used}, 0, 18.5, 45, 210')
                self.assertEqual(row['used_mib'], used)
                self.assertNotIn('used_mib_reported', row)

    def test_use_is_kept_when_the_total_is_unreadable(self):
        row, = snapshot(f'0, {GPU}, 591.44, [N/A], 512, 0, [N/A], 45, 210')
        self.assertEqual((row['total_mib'], row['used_mib'], row['power_w']), (None, 512.0, None))

    def test_an_unreadable_use_is_unknown_but_not_impossible(self):
        row, = snapshot(f'0, {GPU}, 591.44, 24463, [N/A], 0, 18.5, 45, 210')
        self.assertIsNone(row['used_mib'])
        self.assertNotIn('used_mib_reported', row)

    def test_each_card_is_judged_against_its_own_total(self):
        rows = snapshot('0, Small card, 1.0, 8192, 9000, 0, 1, 30, 200', f'1, {GPU}, 1.0, 24463, 9000, 0, 1, 30, 200')
        self.assertEqual([(r['used_mib'], r.get('used_mib_reported')) for r in rows], [(None, 9000.0), (9000.0, None)])

    def test_no_nvidia_smi_gives_no_rows(self):
        with patch('llm_eval.telemetry.command', return_value=None):
            self.assertEqual(telemetry.gpu_snapshot(), [])

    def test_the_sampler_peak_is_unknown_after_an_impossible_reading(self):
        # A lower reading before or after the impossible one is no peak: the card's use in between is unknown.
        readings = iter([f'0, {GPU}, 591.44, 24463, 1479, 0, 18.5, 45, 210', f'0, {GPU}, 591.44, 24463, 18931, 97, 120, 70, 2400',
                         f'0, {GPU}, 591.44, 24463, 17592181874386, 97, 120, 70, 2400', f'0, {GPU}, 591.44, 24463, 1479, 0, 18.5, 45, 210'])
        sampler = telemetry.Sampler()
        with patch('llm_eval.telemetry.command', side_effect=lambda *a, **k: next(readings)):
            for _ in range(4):
                sampler.sample()
        self.assertIsNone(sampler.summary()['gpu_used_mib_peak'])
        self.assertEqual([g['used_mib'] for s in sampler.samples for g in s['gpus']], [1479.0, 18931.0, None, 1479.0])

    def test_the_sampler_peak_skips_an_unreadable_figure(self):
        readings = iter([f'0, {GPU}, 591.44, 24463, 1479, 0, 18.5, 45, 210', f'0, {GPU}, 591.44, 24463, [N/A], 97, 120, 70, 2400',
                         f'0, {GPU}, 591.44, 24463, 18931, 97, 120, 70, 2400'])
        sampler = telemetry.Sampler()
        with patch('llm_eval.telemetry.command', side_effect=lambda *a, **k: next(readings)):
            for _ in range(3):
                sampler.sample()
        self.assertEqual(sampler.summary()['gpu_used_mib_peak'], 18931.0)


class GpuUsedPeakTests(unittest.TestCase):
    def test_the_peak_is_the_highest_reading(self):
        self.assertEqual(telemetry.gpu_used_peak([{'used_mib': 1479.0}, {'used_mib': None}, {}, {'used_mib': 18931.0}]), 18931.0)

    def test_no_reading_gives_no_peak(self):
        self.assertIsNone(telemetry.gpu_used_peak([]))
        self.assertIsNone(telemetry.gpu_used_peak([{'used_mib': None}, {}]))

    def test_one_impossible_figure_makes_the_peak_unknown(self):
        rows = [{'used_mib': 18931.0}, {'used_mib': None, 'used_mib_reported': 17592181874386.0}, {'used_mib': 1479.0}]
        self.assertIsNone(telemetry.gpu_used_peak(rows))
        self.assertIsNone(telemetry.gpu_used_peak(iter(rows)))      # any iterable


class GpuMemoryUsedTests(unittest.TestCase):
    def test_possible_readings_pass_and_impossible_ones_do_not(self):
        cases = [((0, 24463), 0), ((24463, 24463), 24463), ((512.0, None), 512.0), ((None, 24463), None), ((-1, 24463), None),
                 ((-1, None), None), ((24463.5, 24463), None), ((17592181874386.0, 24463.0), None), ((float('nan'), 24463), None),
                 ((float('inf'), None), None)]
        for (used, total), expected in cases:
            with self.subTest(used=used, total=total):
                self.assertEqual(telemetry.gpu_memory_used(used, total), expected)


if __name__ == '__main__':
    unittest.main()
