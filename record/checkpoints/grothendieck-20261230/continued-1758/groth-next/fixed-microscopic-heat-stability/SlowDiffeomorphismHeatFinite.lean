import Lean

/-! Finite rational algebra for singular pair absorption and slow-diffeomorphism Dyson
stability. Cotangent comparison, stochastic coupling, limiting clock kernel and native
prefix surgery are analytic, not asserted as formalized. -/
namespace Bgs.SlowDiffeomorphismHeatFinite

/-- Multiplication of the rational inequality by the positive 1+q denominator. -/
theorem pairAbsorption (q e value : Rat) (hq : 0 ≤ q) (he : 0 ≤ e)
    (heSmall : 2*e ≤ 1) (hvalue : value*(1+q) = -q*q+e*q*(1+q)) :
    2*value ≤ e*e := by
  have hsq : 0 ≤ (q-e)*(q-e) := by
    by_cases h : 0 ≤ q-e
    · exact Rat.mul_nonneg h h
    · have h' : 0 ≤ e-q := by grind
      have hp := Rat.mul_nonneg h' h'
      grind
  have hq2 := Rat.mul_nonneg hq hq
  have hcoef := Rat.mul_nonneg (show 0 ≤ 1-2*e by grind) hq2
  have he2 := Rat.mul_nonneg he he
  have hprod : 2*value*(1+q) ≤ e*e := by grind
  by_cases hh : 2*value ≤ e*e
  · exact hh
  · have hpos : 0 < 2*value-e*e := by grind
    have hden : 0 < 1+q := by grind
    have hp := Rat.mul_pos hpos hden
    have hs := Rat.mul_nonneg he2 hq
    grind

/-- Exact pair splitting for the two derivative weights at a common coupled gap. -/
theorem transformedPairSplit (di dj pi pj kx ky : Rat) :
    2*((di-dj)*kx-(di*pi-dj*pj)*ky) =
      2*(di-dj)*kx-(di-dj)*(pi+pj)*ky-(di+dj)*(pi-pj)*ky := by grind

/-- Normalized energy bound absorbs the remaining Lipschitz derivative contribution. -/
theorem youngEnergy (a b : Rat) : 2*a*b ≤ a*a+b*b := by
  by_cases h : 0 ≤ a-b
  · have hp := Rat.mul_nonneg h h
    grind
  · have h' : 0 ≤ b-a := by grind
    have hp := Rat.mul_nonneg h' h'
    grind

/-- Product normalization of ordered drift-pair sum, with both pair contributions. -/
theorem pairContributionCount (N x : Rat) (hx : 0 ≤ x) (_hN : 1 ≤ N) :
    (N-1)*x ≤ N*x := by grind

/-- Clock Bragg coefficient numerator algebra for reciprocal exponential factors. -/
theorem braggNumerator (e inv : Rat) (h : e*inv=1) : inv*(e-inv)=1-inv*inv := by grind

#print axioms pairAbsorption
#print axioms transformedPairSplit
#print axioms youngEnergy
#print axioms pairContributionCount
#print axioms braggNumerator
end Bgs.SlowDiffeomorphismHeatFinite
