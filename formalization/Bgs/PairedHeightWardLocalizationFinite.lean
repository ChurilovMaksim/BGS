import Lean

/-! Scoped finite scalar kernels. Weighted approximation, uniform integrability
and the native weak law are not formalized. -/
namespace Bgs.PairedHeightWardLocalizationFinite

/-- The reciprocal-square leading term is cancelled in each paired height. -/
theorem pairedKernelNumerator (x y : Rat) :
  2*y*(x*x+4*y*y)-2*y*(x*x+y*y)=6*y*y*y := by grind

/-- Positive paired-kernel numerator at positive height. -/
theorem pairedKernelPositive (y : Rat) (h : 0<y) : 0<6*y*y*y := by
  have h6 : 0<(6:Rat) := by decide
  exact Rat.mul_pos (Rat.mul_pos (Rat.mul_pos h6 h) h) h

/-- For the far pair correction the extra ratio is at most one. -/
theorem strongerFarWeight (x y : Rat) (h : x≤y) (hx : 0≤x) :
  x*x*y≤x*y*y := by
  have hy : 0≤y := by grind
  have hm := Rat.mul_le_mul_of_nonneg_right h (Rat.mul_nonneg hx hy)
  grind

/-- Multiplication by the positive reference guard preserves zero displacement. -/
theorem dampingBalance (c a b d : Rat) (h : a+b+d=0) : c*a+c*b+c*d=0 := by grind

/-- Pair-centered correction keeps the same (negative) self-label sign. -/
theorem centerCorrectionStronger (a b c u v w : Rat) (h : a+b+c=0) :
  a*v+b*u+a*w+c*u+b*w+c*v=-(a*u+b*v+c*w) := by grind

/-- Varying deterministic, then scalar coefficients is an exact telescoping. -/
theorem splitApproximation (g h a b : Rat) : h*b-g*a=h*(b-a)+(h-g)*a := by grind

end Bgs.PairedHeightWardLocalizationFinite
#print axioms Bgs.PairedHeightWardLocalizationFinite.pairedKernelNumerator
#print axioms Bgs.PairedHeightWardLocalizationFinite.pairedKernelPositive
#print axioms Bgs.PairedHeightWardLocalizationFinite.strongerFarWeight
#print axioms Bgs.PairedHeightWardLocalizationFinite.dampingBalance
#print axioms Bgs.PairedHeightWardLocalizationFinite.centerCorrectionStronger
#print axioms Bgs.PairedHeightWardLocalizationFinite.splitApproximation
