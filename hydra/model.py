"""Synthetic integer accounting model; not a deployed protocol."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Ledger:
    assets: int
    liabilities: int

    def valid(self):
        return all(type(x) is int and x >= 0 for x in (self.assets, self.liabilities)) and self.assets >= self.liabilities

    def redeem(self, amount: int):
        if not self.valid() or type(amount) is not int or not 0 <= amount <= self.liabilities:
            raise ValueError("invalid redemption")
        return Ledger(self.assets - amount, self.liabilities - amount)

def consistent_valuation(units: int, price: int, recorded: int) -> bool:
    return all(type(x) is int and x >= 0 for x in (units, price, recorded)) and units * price == recorded
