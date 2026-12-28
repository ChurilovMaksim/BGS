import Lean

/-! Scoped finite dimensions and weight-one line comparison. Neither logarithmic
arc localization nor the matrix-valued time-sieve theorem is axiomatized here. -/
namespace Bgs.PolynomialDigitNeutralSieveFinite

def magnitude (x : Rat) : Rat := if 0 ≤ x then x else -x

theorem neutralForOpposite (x : Rat) (h : x ≠ 0) :
    ¬ (magnitude (-x) ≥ 2*magnitude x) ∧ ¬ (2*magnitude (-x) ≤ magnitude x) := by
  unfold magnitude
  split <;> split <;> grind

theorem centeredRankBudget (k e : Nat) :
    k*(k*k*e) = k*k*k*e := by grind

theorem oneQuarterProduct (r h : Nat) :
    (4:Nat)^(r+h) = 4^r*4^h := by exact Nat.pow_add _ _ _

end Bgs.PolynomialDigitNeutralSieveFinite
