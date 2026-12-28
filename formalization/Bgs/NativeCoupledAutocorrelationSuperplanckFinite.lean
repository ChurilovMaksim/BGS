import Lean

/-! Finite rational ingredients only: unbiased adjacent rounding, centered
phase insertions, and the quadratic Schur drift bound. The matrix spectral
separation and asymptotic quantum estimates are not formalized here. -/
namespace Bgs.NativeCoupledAutocorrelationSuperplanckFinite

/-- The probability of moving upward is the fractional lattice coordinate. -/
theorem neighborMean (p h : Rat) :
    (1-p)*(-h*p)+p*(h*(1-p))=0 := by grind

/-- The exact second moment of the same centered adjacent rounding. -/
theorem neighborSecond (p h : Rat) :
    (1-p)*(-h*p)^2+p*(h*(1-p))^2 = h^2*p*(1-p) := by grind

/-- Two balanced scalar phases cancel, with no phase branch issue. -/
theorem balancedCentering (a b : Rat) : (a-b)-(a-b)=0 := by grind

/-- The scalar nonnegative bound in the Schur-complement estimate. -/
theorem schurQuadratic (a b c k e A B C : Rat)
    (hc : 0 ≤ c) (hk : 0 ≤ k)
    (he : 0 ≤ e) (hB : 0 ≤ B)
    (ha : a ≤ A*e*e) (hbe : b ≤ B*e) (hce : c ≤ C*e) :
    a+b*k*c ≤ (A+B*k*C)*e*e := by
  have hbk : b*k ≤ B*e*k := Rat.mul_le_mul_of_nonneg_right hbe hk
  have hbc : b*k*c ≤ B*e*k*c := Rat.mul_le_mul_of_nonneg_right hbk hc
  have hBek : 0 ≤ B*e*k := Rat.mul_nonneg (Rat.mul_nonneg hB he) hk
  have hcc : B*e*k*c ≤ B*e*k*(C*e) := Rat.mul_le_mul_of_nonneg_left hce hBek
  have hh : b*k*c ≤ B*e*k*(C*e) := Rat.le_trans hbc hcc
  grind

end Bgs.NativeCoupledAutocorrelationSuperplanckFinite
