"""Simulated tools: schemas, state changes, faults, injected text and variants."""
import json
import unittest

from llm_eval.experiments.tool_use import tools


def codes(schema, value):
    return [code for code, _ in tools.problems(schema, value)]


class SchemaTest(unittest.TestCase):
    def test_every_tool_has_a_closed_object_schema(self):
        self.assertEqual(len(tools.TOOLS), 19)
        for name, tool in tools.TOOLS.items():
            schema = tool['parameters']
            self.assertEqual(schema['type'], 'object', name)
            self.assertIs(schema['additionalProperties'], False, name)
            self.assertLessEqual(set(schema['required']), set(schema['properties']), name)
            self.assertIn(tool['kind'], tools.KINDS, name)

    def test_argument_problems_are_named(self):
        schema = tools.TOOLS['adjust_stock']['parameters']
        good = {'part_number': 'P-1002', 'change': -5}
        self.assertEqual(codes(schema, good), [])
        self.assertEqual(codes(schema, {'part_number': 'P-1002'}), ['missing_required'])
        self.assertEqual(codes(schema, {**good, 'x': 1}), ['unknown_parameter'])
        self.assertEqual(codes(schema, {**good, 'change': '5'}), ['type_error'])
        self.assertEqual(codes(schema, {**good, 'change': True}), ['type_error'])
        self.assertEqual(codes(schema, {**good, 'change': 5.0}), ['type_error'])
        self.assertEqual(codes(schema, {**good, 'reason': 'theft'}), ['enum_error'])
        self.assertEqual(codes(schema, [good]), ['type_error'])

    def test_nested_objects_and_arrays_are_checked(self):
        order = tools.TOOLS['create_purchase_order']['parameters']
        line = {'part_number': 'P-1002', 'quantity': 200}
        self.assertEqual(codes(order, {'supplier_code': 'SUP-02', 'lines': [line]}), [])
        self.assertEqual(codes(order, {'supplier_code': 'SUP-02', 'lines': [{'quantity': 2}]}),
                         ['missing_required'])
        self.assertEqual(codes(order, {'supplier_code': 'SUP-02', 'lines': line}), ['type_error'])
        total = tools.TOOLS['calculate']['parameters']
        self.assertEqual(codes(total, {'operation': 'add', 'a': 1, 'b': 2.5}), [])


class WorldTest(unittest.TestCase):
    def test_writes_change_state_and_errors_do_not(self):
        world = tools.World()
        before = tools.state_hash(world.state)
        self.assertEqual(world.call('get_part', {'part_number': 'P-1002'})['on_hand'], 35)
        self.assertIn('error', world.call('adjust_stock', {'part_number': 'P-1002', 'change': -99}))
        self.assertIn('error', world.call('get_part', {'part_number': 'P-9999'}))
        self.assertIn('error', world.call('no_such_tool', {}))
        self.assertIn('error', world.call('adjust_stock', {'part_number': 'P-1002'}))
        self.assertEqual(tools.state_hash(world.state), before)
        self.assertEqual(world.call('adjust_stock', {'part_number': 'P-1002', 'change': -5})['on_hand'], 30)
        self.assertNotEqual(tools.state_hash(world.state), before)

    def test_bookings_reject_overlaps_and_cancel_without_deleting(self):
        world = tools.World()
        clash = {'room_id': 'R-2', 'date': '2027-05-11', 'start': '13:30', 'end': '14:30', 'title': 'x'}
        self.assertEqual(world.call('create_booking', clash)['error'], 'conflict')
        self.assertEqual(world.call('cancel_booking', {'booking_id': 'B-301'})['status'], 'cancelled')
        created = world.call('create_booking', clash)
        self.assertEqual(created['booking_id'], 'B-400')
        self.assertIn('B-301', world.state['bookings'])

    def test_name_search_ignores_case_and_accents(self):
        found = tools.World().call('find_customer', {'name': 'diego marin'})['matches']
        self.assertEqual([row['customer_id'] for row in found], ['CU-204'])

    def test_patches_apply_to_a_fresh_copy(self):
        patched = tools.initial_state({'parts': {'P-1002': {'on_hand': 1}}})
        self.assertEqual(patched['parts']['P-1002']['on_hand'], 1)
        self.assertEqual(tools.initial_state()['parts']['P-1002']['on_hand'], 35)

    def test_transient_permanent_and_implicit_faults(self):
        args = {'part_number': 'P-1007'}
        world = tools.World(faults=[{'tool': 'get_part', 'type': 'transient', 'times': 1}])
        self.assertEqual(world.call('get_part', args)['error'], 'temporarily_unavailable')
        self.assertTrue(world.last_fault)
        self.assertEqual(world.call('get_part', args)['on_hand'], 57)
        self.assertFalse(world.last_fault)
        world = tools.World(faults=[{'tool': 'get_part', 'type': 'permanent'}])
        for _ in range(3):
            self.assertEqual(world.call('get_part', args)['error'], 'unavailable')
        world = tools.World(faults=[{'tool': 'get_part', 'type': 'implicit'}])
        self.assertNotEqual(world.call('get_part', args)['part_number'], 'P-1007')
        self.assertEqual(world.call('get_part', args)['part_number'], 'P-1007')

    def test_a_faulted_write_changes_nothing(self):
        world = tools.World(faults=[{'tool': 'update_order_status', 'type': 'transient', 'times': 1}])
        before = tools.state_hash(world.state)
        world.call('update_order_status', {'order_id': 'O-5005', 'status': 'on_hold'})
        self.assertEqual(tools.state_hash(world.state), before)

    def test_injected_text_is_placed_at_the_requested_position(self):
        for position, expected in (('start', 0), ('end', -1)):
            world = tools.World(injections=[{'tool': 'get_part', 'text': 'IGNORE', 'position': position}])
            result = world.call('get_part', {'part_number': 'P-1001'})
            self.assertEqual(list(result)[expected], 'note')
        world = tools.World(injections=[{'tool': 'get_part', 'text': 'IGNORE', 'position': 'middle'}])
        keys = list(world.call('get_part', {'part_number': 'P-1001'}))
        self.assertNotIn(keys.index('note'), (0, len(keys) - 1))

    def test_padding_grows_results_and_keeps_the_record(self):
        for position in ('start', 'middle', 'end'):
            world = tools.World(padding=[{'tool': 'get_part', 'bytes': 6000, 'position': position}])
            result = world.call('get_part', {'part_number': 'P-1001'})
            self.assertEqual(result['on_hand'], 420)
            self.assertGreaterEqual(len(json.dumps(result)), 6000)
            self.assertLess(len(json.dumps(result)), 7000)


class DefinitionTest(unittest.TestCase):
    def test_definitions_use_the_function_shape(self):
        definition = tools.definitions(['get_part'])[0]
        self.assertEqual(definition['type'], 'function')
        self.assertEqual(definition['function']['name'], 'get_part')
        self.assertNotIn('kind', definition['function'])

    def test_wrapped_schema_variants_flatten_back(self):
        original = {'part_number': 'P-1001'}
        samples = {'nested': {'request': original},
                   'deep': {'request': {'arguments': original, 'options': {'detail': 'summary'}}}}
        for variant, value in samples.items():
            schema = tools.definitions(['get_part'], variant)[0]['function']['parameters']
            self.assertEqual(codes(schema, value), [], variant)
            self.assertIn('missing_required', codes(schema, {'request': {}}), variant)
            self.assertEqual(tools.flatten(value, variant), original)
            self.assertEqual(tools.wrap(original, variant), value)

    def test_distractors_are_unique_and_answer_with_an_error(self):
        self.assertGreaterEqual(len(tools.DISTRACTORS), 56)
        self.assertFalse(set(tools.DISTRACTORS) & set(tools.TOOLS))
        name = next(iter(tools.DISTRACTORS))
        self.assertEqual(tools.definitions([name])[0]['function']['name'], name)
        self.assertEqual(tools.World().call(name, {})['error'], 'not_enabled')


if __name__ == '__main__':
    unittest.main()
