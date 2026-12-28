import Std
/-! Finite algebra of the largest-time-block and integer-closure proof, not its dynamical estimates. -/
namespace MultiArcQuotient
/-- The dropped g-block contains at least its mean share of the uncontrolled sites. -/
theorem timeDrop (k n b : Int) (h:b≤k*n): k*(b-n)≤(k-1)*b := by
  calc k*(b-n)=k*b-k*n := by grind
       _≤k*b-b := by omega
       _=(k-1)*b := by grind
/-- Scalar model of exactly recovering a starting lift from a measured weighted sum. -/
theorem positiveFactorUnique (a x y z : Int) (ha:a≠0) (hx:a*x=z) (hy:a*y=z) : x=y := Int.eq_of_mul_eq_mul_left ha (hx.trans hy.symm)
/-- A common certificate loses at most four edges per component in the difference-seam trim. -/
theorem safeCut (m k q e : Int) (h:m-k-4*q≤m-e):e≤k+4*q := by omega
/-- Four thirds of the old uniform quarter threshold is exactly the imprimitive worst case at k=2. -/
theorem thresholdSamples : (2*(2:Nat)-1)*1=3*(2-1) ∧ (2*(3:Nat)-1)*2=5*(3-1) := by decide
/-- Two safe centered real lifts subtract without hitting the half seam (cleared-denominator bound). -/
theorem differenceSeam (d a b : Int) (hd:0<d) (ha:-d≤8*a ∧ 8*a≤d) (hb:-d≤8*b ∧ 8*b≤d): -d<2*(a-b) ∧ 2*(a-b)<d := by omega
#print axioms timeDrop
#print axioms positiveFactorUnique
#print axioms safeCut
#print axioms thresholdSamples
#print axioms differenceSeam
end MultiArcQuotient
