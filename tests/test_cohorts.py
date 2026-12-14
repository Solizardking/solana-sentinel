import sqlite3
import unittest
from decimal import Decimal
from market.cohorts import initialize, record, observations

class CohortTests(unittest.TestCase):
    def test_observations(self):
        with sqlite3.connect(":memory:") as db:
            initialize(db)
            record(db, "synthetic", "2026-12-01T00:00:00+00:00", "1200.25")
            self.assertEqual(observations(db, "synthetic")[0][1], Decimal("1200.25"))
            self.assertEqual(observations(db, "missing"), [])
            with self.assertRaises(sqlite3.IntegrityError):
                record(db, "synthetic", "2026-12-01T00:00:00+00:00", 0)
            with self.assertRaises(ValueError):
                record(db, "synthetic", "2026-12-01T00:00:00", 0)
            with self.assertRaises(ValueError):
                record(db, "synthetic", "2026-12-02T00:00:00+00:00", "NaN")
