import unittest
from pathlib import Path

import app


class ProjectTests(unittest.TestCase):
    def test_flags_and_match_scope(self):
        sample = Path('sshd_config.example').read_text()
        self.assertEqual(len(app.audit(sample, 0o600)), 2)
        self.assertEqual(len(app.audit(sample, 0o662)), 3)
        self.assertEqual(app.audit('Match User guest\nPermitRootLogin yes', 0o600), [])
        self.assertEqual(len(app.audit('Include config.d/*', 0o600)), 1)
