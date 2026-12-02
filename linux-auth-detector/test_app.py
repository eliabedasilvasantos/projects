import json
import unittest
from pathlib import Path

import app


class ProjectTests(unittest.TestCase):
    def test_sample_and_normal_login(self):
        lines = Path('sample.log').read_text().splitlines()
        self.assertEqual(app.detect(lines[:1]), [])
        self.assertEqual(app.detect(lines[:3]), [])
        self.assertEqual(app.detect(lines, seconds=30), [])
        actual = app.detect(reversed(lines))
        self.assertEqual({item['dimension'] for item in actual}, {'account', 'ip'})
        self.assertEqual(app.detect(lines), json.loads(Path('alerts.json').read_text()))
