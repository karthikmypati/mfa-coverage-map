import json
import unittest
from pathlib import Path

from main import analyze


class AnalysisTest(unittest.TestCase):
    def check_result(self, data, expected):
        result = json.loads(json.dumps(analyze(data), allow_nan=False))
        self.assertEqual(result, expected)

    def test_documented_example(self):
        example = Path(__file__).with_name("example.json").read_text(encoding="utf-8")
        self.check_result(json.loads(example), {'IT': {'percent': 50, 'pending': ['u2']}, 'HR': {'percent': 100, 'pending': []}})

    def test_second_case(self):
        self.check_result([['A', 'b', False], ['A', 'b', True]], {'A': {'percent': 100, 'pending': []}})


if __name__ == "__main__":
    unittest.main()
