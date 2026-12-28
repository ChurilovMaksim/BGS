import Std
/-! Narrow central-charge, segment arithmetic and contraction budgets only.
No formalization of native semiclassical balancing or Haar representation theory. -/
namespace Bgs.ClosedGaugeBridgeFullComplexGaussianFinite

/-- A nonzero central charge of absolute value smaller than dimension
cannot be the sum of a constant integer weight vector. -/
theorem nonconstantCharge (N c k : Int) (hN : 0<N) (hlo : -N<c) (hhi : c<N)
    (hc : c≠0) (h : c=N*k) : False := by
  by_cases hk : k=0
  · subst k; simp at h; contradiction
  · have hs : k≤ -1 ∨ 1≤k := by omega
    rcases hs with hs | hs
    · have hmul := Int.mul_le_mul_of_nonneg_left hs (by omega : 0≤N)
      simp at hmul
      omega
    · have hmul := Int.mul_le_mul_of_nonneg_left hs (by omega : 0≤N)
      simp at hmul
      omega

/-- The imbalance moment coefficient budget stays valid after a scalar
Cauchy estimate and balanced comparison have been inserted. -/
theorem phaseRobustBudget (weightedSq coefficientSq haar epsilon : Nat)
    (h1 : weightedSq≤coefficientSq) (h2 : coefficientSq≤haar+epsilon) :
    weightedSq≤haar+epsilon := by omega

/-- Long segment count loses at most one full length per anchor interval. -/
theorem segmentCount (d M L rem k : Nat) (h : d=M*L+rem) (hr : rem≤k*L) :
    d≤(M+k)*L := by rw [Nat.add_mul]; omega

/-- Product of two contraction upper bounds: independence permits direct
ordered multiplication rather than an entropy penalty. -/
theorem orderedBudget (a b c d : Nat) (h1 : a≤c) (h2 : b≤d) :
    a*b≤c*d := Nat.mul_le_mul h1 h2

/-- Trace bound after the dimension factor is retained, no zero-rank trick. -/
theorem traceBudget (actualSq capSq dim : Nat) (h : actualSq≤capSq) :
    actualSq*dim≤capSq*dim := Nat.mul_le_mul_right dim h

end Bgs.ClosedGaugeBridgeFullComplexGaussianFinite
#print axioms Bgs.ClosedGaugeBridgeFullComplexGaussianFinite.nonconstantCharge
#print axioms Bgs.ClosedGaugeBridgeFullComplexGaussianFinite.phaseRobustBudget
#print axioms Bgs.ClosedGaugeBridgeFullComplexGaussianFinite.segmentCount
#print axioms Bgs.ClosedGaugeBridgeFullComplexGaussianFinite.orderedBudget
#print axioms Bgs.ClosedGaugeBridgeFullComplexGaussianFinite.traceBudget
