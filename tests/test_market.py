import io
import os
import unittest
from unittest.mock import patch
from market.coingecko import request_market
from market.survival import summarize

class MarketTests(unittest.TestCase):
    def test_mock_provider(self):
        def fake(req, timeout):
            self.assertEqual(req.full_url, "https://pro-api.coingecko.com/api/v3/onchain/networks/solana/new_pools")
            self.assertEqual(req.get_header("X-cg-pro-api-key"), "synthetic")
            return io.BytesIO(b'{"data":[]}')
        with patch.dict(os.environ, {"COINGECKO_API_KEY":"synthetic"}):
            self.assertEqual(request_market("new_pools", opener=fake), {"data":[]})

    def test_missing_is_not_failure(self):
        result = summarize([2000, 500, None], 1000)
        self.assertEqual(result["observed_survival_rate"], 0.5)
        self.assertEqual(result["missing"], 1)
        self.assertIsNone(summarize([None], 1000)["observed_survival_rate"])
