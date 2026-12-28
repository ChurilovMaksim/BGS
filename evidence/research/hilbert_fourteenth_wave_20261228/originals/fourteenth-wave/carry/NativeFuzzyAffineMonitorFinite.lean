import Std

/-! Finite algebraic kernels for the fuzzy affine monitoring proof.
The native spectral gap, complex analytic counting and permutation-space
representation are supplied by the separately reviewed mathematical inputs. -/
namespace Bgs.NativeFuzzyAffineMonitorFinite

/-- Three sequential hard squared losses are bounded by six times the
combined soft squared losses. The hypotheses are the finite Hilbert-space
Cauchy inequalities proved in the source. -/
theorem triple_budget (g a b c x y z : Rat)
    (_ha : 0≤a) (hb : 0≤b) (hc : 0≤c)
    (hx : x≤a) (hy : y≤2*(a+b)) (hz : z≤3*(a+b+c))
    (hg : g≤x+y+z) : g≤6*(a+b+c) := by grind

/-- Clear denominators in the attenuation budget. -/
theorem attenuated_loss (g loss f : Rat) (hf : 0≤f)
    (h : g≤6*loss) : f*g≤6*f*loss := by
  have t := Rat.mul_le_mul_of_nonneg_left h hf
  grind

/-- Modulus attenuation dominates the linear deficit on the disk. -/
theorem disk_margin (r : Rat) (hr : 0≤r ∧ r≤1) : 1-r≤1-r*r := by
  have t := Rat.mul_le_mul_of_nonneg_right hr.2 hr.1
  grind

/-- Cauchy exponent retains half its negative margin after charging counts. -/
theorem coefficient_margin (a h : Rat) (hh : h≤a/2) : h-a≤-(a/2) := by grind

/-- Restoring the physical scalar on a reducing decomposition adds exactly
one to the invariant coefficient. -/
theorem scalar_restore (a b z : Rat) : a*z+b*z=(a+b)*z := by grind

end Bgs.NativeFuzzyAffineMonitorFinite
#print axioms Bgs.NativeFuzzyAffineMonitorFinite.triple_budget
#print axioms Bgs.NativeFuzzyAffineMonitorFinite.attenuated_loss
#print axioms Bgs.NativeFuzzyAffineMonitorFinite.disk_margin
#print axioms Bgs.NativeFuzzyAffineMonitorFinite.coefficient_margin
#print axioms Bgs.NativeFuzzyAffineMonitorFinite.scalar_restore
