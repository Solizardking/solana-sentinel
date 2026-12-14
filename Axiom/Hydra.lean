import Lean

namespace Hydra

theorem redemption_solvency (a l r : Nat) (h : l ≤ a) :
    l - r ≤ a - r := by omega

theorem asset_conservation (a l r : Nat) (h : l ≤ a) (hr : r ≤ l) :
    (a - r) + r = a := by omega

theorem liability_conservation (l r : Nat) (hr : r ≤ l) :
    (l - r) + r = l := by omega

theorem equity_preservation (a l r : Nat) (h : l ≤ a) (hr : r ≤ l) :
    (a - r) - (l - r) = a - l := by omega

def consistentValuation (q p v : Nat) : Prop := q * p = v

theorem valuation_unique (q p v w : Nat)
    (hv : consistentValuation q p v) (hw : consistentValuation q p w) :
    v = w := by
  exact hv.symm.trans hw

end Hydra

#print axioms Hydra.redemption_solvency
#print axioms Hydra.asset_conservation
#print axioms Hydra.liability_conservation
#print axioms Hydra.equity_preservation
#print axioms Hydra.valuation_unique
