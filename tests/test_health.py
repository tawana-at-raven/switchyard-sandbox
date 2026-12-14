import sqlite3
import tempfile
import unittest
from pathlib import Path

import migrate
from app import health


class HealthTest(unittest.TestCase):
    def test_migrated_db_is_healthy(self):
        with tempfile.TemporaryDirectory() as d:
            db = str(Path(d) / "app.db")
            sqlite3.connect(db).close()
            self.assertEqual(migrate.main(db, check_only=True), migrate.PENDING)
            migrate.main(db, check_only=False)
            self.assertEqual(migrate.main(db, check_only=True), 0)
            self.assertIsNone(health.check(db))

    def test_empty_db_is_unhealthy(self):
        with tempfile.TemporaryDirectory() as d:
            db = str(Path(d) / "app.db")
            sqlite3.connect(db).close()
            self.assertIn("schema 0", health.check(db))
