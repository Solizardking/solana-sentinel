import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class FeedTests(unittest.TestCase):
    def test_public_index(self):
        feed = json.loads((ROOT / "public/feed.json").read_text())
        self.assertEqual(feed["schema_version"], "1.0")
        self.assertIs(feed["production_authorized"], False)
        self.assertEqual(feed["publication_mode"], "manual-reviewed-static")
        ids = set()
        for item in feed["items"]:
            self.assertNotIn(item["id"], ids)
            ids.add(item["id"])
            self.assertIn(item["status"], {"reported", "implementation-published"})
            self.assertTrue(item["limitations"].strip())
            target = (ROOT / item["path"]).resolve()
            self.assertTrue(target.is_relative_to(ROOT))
            self.assertTrue(target.is_file())
        self.assertTrue(ids)
