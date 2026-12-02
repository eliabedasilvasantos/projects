import unittest
from pathlib import Path

import app


class ProjectTests(unittest.TestCase):
    def test_snapshot_and_changes(self):
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as folder:
            root = Path(folder)
            for name in ('retain', 'modify', 'remove'):
                (root / name).write_text('old')
            before = app.snapshot(root)
            (root / 'modify').write_text('new')
            (root / 'remove').unlink()
            (root / 'add').write_text('new')
            self.assertEqual(app.compare(before, app.snapshot(root)),
                             {'added': ['add'], 'removed': ['remove'], 'modified': ['modify']})
