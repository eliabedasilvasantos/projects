import json
import unittest
from pathlib import Path

import app


class ProjectTests(unittest.TestCase):
    def test_timeline(self):
        import csv
        with Path('evidence.csv').open() as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual(app.timeline(reversed(rows)), rows)
        self.assertEqual(len(json.loads(Path('alerts.json').read_text())), 2)
