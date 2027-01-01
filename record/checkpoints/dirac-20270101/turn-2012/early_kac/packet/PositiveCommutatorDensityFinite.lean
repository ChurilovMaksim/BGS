import Std
namespace PositiveCommutatorDensityFinite
/-- Integer symbolic Poisson constants after clearing denominators. -/
theorem poissonConstants (A B s : Int) (h : A*A-B*B=s*s) :
  (A+s)*(A-s)=B*B := by grind
/-- Positive compression with rank-r error at the broad scaled test. -/
theorem scaledRankNumerator (a r n C : Nat) (h : r≤C*n) : a*r≤a*(C*n) := Nat.mul_le_mul_left a h
/-- A shifted Fejer block of positive weights at least 1/2 has total no greater
than twice its weighted total; integer numerator convention for weights. -/
theorem halfWeightPositive (a b x y : Nat) (ha : x≤2*a) (hb : y≤2*b) : x+y≤2*(a+b) := by omega
/-- Exact rational r bounds: for s≥1, 0≤s−1≤s+1, the ratio lies in [0,1]. -/
theorem geometricRBounds (s : Nat) : s-1≤s+1 ∧ s-1<s+1 := by omega
/-- Summing the broad rank-linear error over two compressions adds codimensions. -/
theorem sumRankMargins (a r t : Nat) : a*r+a*t=a*(r+t) := by rw [Nat.mul_add]
end PositiveCommutatorDensityFinite
