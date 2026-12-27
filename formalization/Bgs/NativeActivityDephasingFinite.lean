import Std

/-! Finite algebraic kernels for the actual activity polynomial proof.
The Hilbert projection and complex analytic Cauchy arguments remain in
its mathematical note, not claimed formalized here. -/
namespace Bgs.NativeActivityDephasingFinite

/-- Compare the first two soft loss costs to a hard one-step loss. -/
theorem soft_margin (q a b : Rat) (hq : 0≤q ∧ q≤1)
    (ha : 0≤a) (hb : 0≤b) (h : q*(1-a)≤2*(a+b)) : q≤3*(a+b) := by
  have t := Rat.mul_le_mul_of_nonneg_right hq.2 ha
  grind

/-- For complex attenuation of modulus r, squared singular loss dominates
1-r on the closed unit disk. -/
theorem attenuation_margin (r : Rat) (hr : 0≤r ∧ r≤1) : 1-r≤1-r*r := by
  have h := Rat.mul_le_mul_of_nonneg_right hr.2 hr.1
  grind

/-- Exact active count is unchanged by coordinate sign reversal when a
zero/nonzero indicator is the selection, expressed via integer signs. -/
theorem active_sign (a : Int) : (a=0 ↔ -a=0) := by omega

/-- A fixed fraction of a simplex Cauchy coefficient exponent is left
negative after charging the coefficient-radius factor. -/
theorem cauchy_margin (gamma d h : Rat) (hh : h≤gamma*d/4) :
  h-gamma*d/2≤ -(gamma*d/4) := by grind

end Bgs.NativeActivityDephasingFinite
#print axioms Bgs.NativeActivityDephasingFinite.soft_margin
#print axioms Bgs.NativeActivityDephasingFinite.attenuation_margin
#print axioms Bgs.NativeActivityDephasingFinite.active_sign
#print axioms Bgs.NativeActivityDephasingFinite.cauchy_margin
