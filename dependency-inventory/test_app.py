import json
import unittest
from pathlib import Path

import app


class ProjectTests(unittest.TestCase):
    def test_inventory_and_rejection(self):
        data = json.loads(Path('advisories.json').read_text())
        result = app.inventory(['Demo_Parser==1.0', 'demo-parser==1.0', 'demo-parser==2.0'], data)
        self.assertEqual(len(result['packages']), 2)
        self.assertEqual([item['id'] for item in result['simulated_findings']], ['SIM-001'])
        with self.assertRaises(ValueError):
            app.inventory(['demo-parser>=1.0'], data)
