import unittest
from dataclasses import asdict
import json
from unittest.mock import Mock
from structured_output import Ticket, classify, validate

GOOD = '{"category":"technical","priority":"high","summary":"Cannot sign in."}'


class StructuredOutputTests(unittest.TestCase):
    def test_valid_typed_result(self):
        self.assertIsInstance(validate(GOOD), Ticket)

    def test_malformed(self):
        with self.assertRaises(ValueError):
            validate('not JSON')

    def test_missing_extra_duplicate(self):
        for raw in ['{"category":"technical"}', GOOD[:-1] + ',"extra":1}',
                    GOOD[:-1] + ',"category":"billing"}']:
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                validate(raw)

    def test_wrong_type(self):
        with self.assertRaises(ValueError):
            validate(GOOD.replace('"high"', '7'))

    def test_invalid_enum(self):
        with self.assertRaises(ValueError):
            validate(GOOD.replace('"high"', '"urgent"'))

    def test_summary_constraints(self):
        for summary in ['', '   ', 'x' * 161]:
            with self.subTest(summary=summary), self.assertRaises(ValueError):
                validate(json.dumps(dict(category='technical', priority='high', summary=summary)))

    def test_retry_repair(self):
        model = Mock(side_effect=['not JSON', GOOD.replace('"high"', '7'), GOOD])
        self.assertEqual(classify('Cannot sign in', model), validate(GOOD))
        self.assertEqual(model.call_count, 3)
        self.assertIn('failed validation', model.call_args.args[0])

    def test_fallback_is_valid(self):
        model = Mock(return_value='bad')
        result = classify('test', model)
        self.assertEqual(model.call_count, 3)
        self.assertEqual(result.category, 'unknown')
        self.assertEqual(validate(json.dumps(asdict(result))), result)

    def test_model_unavailable(self):
        model = Mock(side_effect=OSError('offline'))
        self.assertEqual(classify('test', model).priority, 'unknown')
        self.assertEqual(model.call_count, 3)


if __name__ == '__main__':
    unittest.main()
