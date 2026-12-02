import unittest
from pathlib import Path

import app


class ProjectTests(unittest.TestCase):
    def test_sample_and_small_bucket(self):
        import csv
        with Path('sample.csv').open() as source:
            rows = list(csv.DictReader(source))
        self.assertEqual(app.analyze(rows[:2]), [])
        alert, = app.analyze(rows)
        self.assertEqual(alert['total'], 3)
        self.assertEqual(alert['reasons'], ['failure_ratio', 'volume_growth'])
