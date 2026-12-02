import json
import unittest
from pathlib import Path
import app

class ProjectTests(unittest.TestCase):
    def test_import_filter_and_update(self):
        import sqlite3
        rows = json.loads(Path('alerts.json').read_text())
        with sqlite3.connect(':memory:') as db:
            app.setup(db, rows); app.setup(db, rows)
            self.assertEqual(len(app.search(db)), 2)
            hit, = app.search(db, 'maria')
            self.assertTrue(app.update(db, hit['id'], 'investigating', 'Verificar log'))
            self.assertEqual(app.search(db, 'maria')[0]['notes'], 'Verificar log')
            self.assertEqual(app.search(db, since='2027'), [])
            with self.assertRaises(ValueError): app.update(db, hit['id'], 'bad', '')
