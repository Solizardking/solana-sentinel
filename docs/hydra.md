# HYDRA synthetic accounting model

This isolated integer model is a new public research fixture, not a reproduction of Hylo or the existing internal HYDRA test inventory. Assets and liabilities use a single abstract unit. Redemption reduces both by the same amount, preserving their difference. The valuation predicate checks exact integer multiplication only.

Run from the repository root: python -m unittest discover -s tests -v

Bounded enumeration is not a universal proof. No oracle freshness, market dynamics, rounding, token decimals, executable correspondence or deployed protocol behavior is modeled. AXIOM formal specifications and HADES independent reproduction remain pending. No production authorization follows from these tests.
