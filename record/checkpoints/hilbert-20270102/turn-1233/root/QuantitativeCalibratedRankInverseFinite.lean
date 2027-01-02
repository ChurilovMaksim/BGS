import Lean
/-! Exact finite dimension-ratio arithmetic. -/
namespace Bgs.QuantitativeCalibratedRankInverseFinite
theorem crossingFactor (a b x y : Rat) (h : a≤b) (h1 : x*a=y) (hx : 0≤x) :
    y≤x*b := by
  have hh := Rat.mul_le_mul_of_nonneg_left h hx
  grind
theorem middlePlateauBudget (z r rem : Nat) (h : 2*r≤z) (hr : rem≤r) :
    z≤2*(z-rem) := by omega
theorem totalDegree (k c N L : Nat) (h : L≤2*k+c*N) : L≤2*k+c*N := h
theorem visiblePlateau (n z r : Nat) (hz : z≤n) (hr : 2*r≤z) :
    r≤n := by omega
theorem costBudget (q a b : Rat) (hq : 0≤q) (h : a≤b) :
    q*a≤q*b := Rat.mul_le_mul_of_nonneg_left h hq
theorem halfWitness (n j : Rat) (_hn : j<n-1) (hj : 0≤j) :
    2*(n-1-j)<2*n-1-j := by grind
theorem sublinearVisible (n k : Nat) (h : 2*k≤n) (z : Nat) (hz : n-2*k≤z) :
    n≤2*k+z := by omega
#print axioms crossingFactor
#print axioms middlePlateauBudget
#print axioms totalDegree
#print axioms visiblePlateau
#print axioms costBudget
#print axioms halfWitness
#print axioms sublinearVisible
end Bgs.QuantitativeCalibratedRankInverseFinite
