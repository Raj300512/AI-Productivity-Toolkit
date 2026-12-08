import unittest
from evaluate import score_response


class EvaluationTests(unittest.TestCase):
    expected = {"category": "billing", "priority": "high"}

    def test_valid(self):
        self.assertEqual(score_response('{"category":"billing","priority":"high"}', self.expected), (True, True, True))

    def test_plain_text(self):
        self.assertEqual(score_response('billing', self.expected), (False, False, False))

    def test_missing_priority(self):
        self.assertEqual(score_response('{"category":"billing"}', self.expected), (False, True, False))

    def test_wrong_priority(self):
        self.assertEqual(score_response('{"category":"billing","priority":"normal"}', self.expected), (True, True, False))

    def test_invalid_type(self):
        self.assertEqual(score_response('{"category":[],"priority":"high"}', self.expected), (False, False, True))

    def test_extra_key(self):
        self.assertEqual(score_response('{"category":"billing","priority":"high","extra":0}', self.expected), (False, True, True))


if __name__ == '__main__':
    unittest.main()
