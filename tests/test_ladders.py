import copy
import json
from pathlib import Path
import tempfile
import unittest

from llm_eval.common import read_json

ROOT = Path(__file__).resolve().parents[1]


def ladder(**changes):
    value = {'id': 'toy-2b', 'model_id': 'toy-2b', 'base_model': 'maker/Toy-2B', 'source_repo': 'quantizer/Toy-2B-GGUF',
             'source_revision': 'a' * 40, 'reference': 'Q8_0', 'max_quality_loss': 0.05, 'minimum_sources': 10,
             'rungs': [{'precision': 'Q4_K_M', 'files': [{'path': 'toy-Q4_K_M.gguf', 'bytes': 10, 'sha256': '1' * 64}]},
                       {'precision': 'Q8_0', 'files': [{'path': 'toy-Q8_0.gguf', 'bytes': 20, 'sha256': '2' * 64}]}]}
    return {**value, **changes}


def document(*ladders):
    return {'schema_version': 1, 'checked_on': '2026-12-25', 'scope': 'test', 'ladders': list(ladders)}


class LadderFileTests(unittest.TestCase):
    def test_the_shipped_ladders_load_and_each_names_a_reference_rung(self):
        from llm_eval.ladders import load
        ladders = {item['id']: item for item in load(ROOT)}
        self.assertEqual(set(ladders), {'gemma4-31b', 'gemma4-e4b'})
        self.assertEqual([rung['precision'] for rung in ladders['gemma4-31b']['rungs']], ['Q4_K_M', 'Q6_K', 'Q8_0'])
        self.assertEqual([rung['precision'] for rung in ladders['gemma4-e4b']['rungs']], ['Q4_K_M', 'Q8_0', 'BF16'])
        for item in ladders.values():
            self.assertEqual(item['reference'], 'Q8_0')
            self.assertIn(item['reference'], [rung['precision'] for rung in item['rungs']])

    def test_a_checkout_without_the_file_has_no_ladders(self):
        from llm_eval.ladders import load
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(load(tmp), [])

    def test_a_file_hash_names_its_ladder_its_precision_and_whether_it_is_the_reference(self):
        from llm_eval.ladders import rungs, validate
        found = rungs(validate(document(ladder()))['ladders'])
        self.assertEqual(found['1' * 64], {'id': 'toy-2b', 'precision': 'Q4_K_M', 'reference': False})
        self.assertEqual(found['2' * 64], {'id': 'toy-2b', 'precision': 'Q8_0', 'reference': True})
        self.assertNotIn('3' * 64, found)

    def test_a_ladder_that_cannot_be_compared_or_recognized_is_refused(self):
        from llm_eval.ladders import validate
        one_rung = ladder(rungs=ladder()['rungs'][:1], reference='Q4_K_M')
        repeated = ladder(rungs=[ladder()['rungs'][0], ladder()['rungs'][0]], reference='Q4_K_M')
        shared = copy.deepcopy(ladder())
        shared['rungs'][1]['files'][0]['sha256'] = '1' * 64
        short = copy.deepcopy(ladder())
        short['rungs'][0]['files'][0]['sha256'] = '1' * 63
        empty = copy.deepcopy(ladder())
        empty['rungs'][0]['files'] = []
        bad = [document(ladder(), ladder()), document(ladder(reference='Q6_K')), document(one_rung), document(repeated),
               document(shared), document(short), document(empty), document(ladder(source_revision='main')),
               document(ladder(max_quality_loss=-0.1)), document(ladder(max_quality_loss=True)),
               document(ladder(minimum_sources=1)), document(ladder(id='Toy 2B')), document(ladder(extra=1)),
               {**document(ladder()), 'schema_version': 2}]
        for value in bad:
            with self.subTest(value=json.dumps(value)[:120]), self.assertRaises(ValueError):
                validate(value)
        self.assertEqual(len(validate(document(ladder()))['ladders']), 1)

    def test_one_file_cannot_stand_on_two_ladders(self):
        from llm_eval.ladders import validate
        other = ladder(id='toy-2b-again')
        with self.assertRaises(ValueError):
            validate(document(ladder(), other))


class ShippedLadderTests(unittest.TestCase):
    def test_a_rung_that_the_catalog_also_pins_at_the_same_commit_is_the_same_file(self):
        from llm_eval.ladders import load
        pins = {(pin['source_repo'], pin['source_revision'], pin['precision']): pin['files']
                for pin in read_json(ROOT / 'catalog/model-artifacts.json')['artifacts']}
        shared = 0
        for item in load(ROOT):
            for rung in item['rungs']:
                files = pins.get((item['source_repo'], item['source_revision'], rung['precision']))
                if files is not None:
                    shared += 1
                    self.assertEqual(rung['files'], files, f"{item['id']} {rung['precision']}")
        self.assertGreaterEqual(shared, 1)      # the Q8_0 rung of gemma4-31b is the catalog's artifact


if __name__ == '__main__':
    unittest.main()
