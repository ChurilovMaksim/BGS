import Lean
/-! Exact finite arithmetic of the literal pair-loss and bounded compression.
    These explicit lemmas are not a formalization of the Gaussian field or analytic trace estimates. -/
namespace Bgs.CriticalFilteredLiteralUnmarkedFinite

theorem noCross (a b e d : Rat) (h : 2*e + d < b-a) : d < (b-e) - (a+e) := by grind
theorem twoEnds (a z b d : Rat) (h : b-a > 2*d) : d < z-a ∨ d < b-z := by grind
theorem compactInverse (t q : Rat) (h : t ≤ q*(1+t)) (hl:q≤1/2) (ht:0≤t) :
    t≤2*q := by
  have hh := Rat.mul_le_mul_of_nonneg_right hl ht
  grind
theorem literalDiameterBudget : (16:Nat) * 41^(2*23) * 100000 < 5*10^80 := by decide
theorem literalComponentsThrough25 : (16:Nat) * 41^(2*25) < 14*5*10^80 := by decide
theorem rationalCapTarget : (22:Nat)*4001 < 100000 := by decide
theorem covarianceArithmetic (r : Rat) : (2/3-1/2)*r^2-r^2/24 = r^2/8 := by grind
theorem completeRemainder (n t : Nat) (h:41*t=5*n) : 205*(n-t)*4=144*n*5 := by omega
theorem totalOrderedFromSquares (sumSq n : Int) (h: 5*sumSq=42*n-37) : 5*(sumSq-n)=37*(n-1) := by omega
theorem markovFailureClear (w x : Rat) (h: 50*x ≤ w) : 10*(5*x) ≤ w := by grind
theorem countGuardFinite : 25*185*50^2 < 4000^2 := by decide
#print axioms noCross
#print axioms twoEnds
#print axioms compactInverse
#print axioms literalDiameterBudget
#print axioms literalComponentsThrough25
#print axioms rationalCapTarget
#print axioms covarianceArithmetic
#print axioms completeRemainder
#print axioms totalOrderedFromSquares
#print axioms markovFailureClear
#print axioms countGuardFinite
end Bgs.CriticalFilteredLiteralUnmarkedFinite
