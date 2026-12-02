import unittest
import app

class ProjectTests(unittest.TestCase):
    def test_role_matrix_and_audit(self):
        import sqlite3
        with sqlite3.connect(':memory:') as db:
            app.setup(db)
            for role, expected in [('reader', (True, False)), ('admin', (True, True)), (None, (False, False))]:
                actual = tuple(app.decide(db, role or 'anonymous', role, action) for action in ('read', 'audit'))
                self.assertEqual(actual, expected)
            self.assertEqual(db.execute('SELECT count(*) FROM audit').fetchone()[0], 6)
