import unittest
from datetime import datetime, timezone
from decision.engine import assess

class DecisionTests(unittest.TestCase):
    def test_policy(self):
        now = datetime(2026,12,14,tzinfo=timezone.utc)
        obs = {"source":"coingecko","asset":"synthetic","observed_at":now.isoformat(),"liquidity_usd":"500"}
        self.assertEqual(assess(obs,now)["decision"],"REVIEW")
        self.assertFalse(assess(obs,now)["execution_authorized"])
        self.assertEqual(assess(dict(obs,liquidity_usd="2000"),now)["decision"],"OBSERVE")
        self.assertEqual(assess(dict(obs,liquidity_usd="NaN"),now)["decision"],"ABSTAIN")
        self.assertEqual(assess(dict(obs,observed_at="2026-12-13T00:00:00+00:00"),now)["decision"],"ABSTAIN")
        self.assertEqual(assess({},now)["decision"],"ABSTAIN")
