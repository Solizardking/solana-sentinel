import unittest
from hydra.model import Ledger, consistent_valuation

class HydraTests(unittest.TestCase):
    def test_bounded_redemption(self):
        for assets in range(21):
            for liabilities in range(assets + 1):
                before = Ledger(assets, liabilities)
                for amount in range(liabilities + 1):
                    after = before.redeem(amount)
                    self.assertTrue(after.valid())
                    self.assertEqual(before.assets - after.assets, amount)
                    self.assertEqual(before.liabilities - after.liabilities, amount)
                    self.assertEqual(before.assets - before.liabilities, after.assets - after.liabilities)

    def test_invalid(self):
        for ledger, amount in [(Ledger(1, 2), 0), (Ledger(-1, 0), 0), (Ledger(3, 2), 3), (Ledger(3, 2), -1), (Ledger(3, 2), True)]:
            with self.assertRaises(ValueError):
                ledger.redeem(amount)

    def test_valuation(self):
        for units in range(11):
            for price in range(11):
                self.assertTrue(consistent_valuation(units, price, units * price))
                self.assertFalse(consistent_valuation(units, price, units * price + 1))
