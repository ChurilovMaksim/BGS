import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Clearing the exact midpoint phases before a CRT Weyl factorization.
This module checks the integer arithmetic, not the operator factorization
or the transcendence argument. -/
namespace Bgs.EvenCRTMidpointArithmetic

theorem phase_difference (d m r s a b j k : ℤ) :
    m*r*b*(2*j+a) + d*s*b*(2*k+a) -
      b*(2*(m*r*j+d*s*k)+a) = a*b*(m*r+d*s-1) := by
  ring

theorem exact_bezout_phase (d m r s a b j k : ℤ) (h : m*r+d*s=1) :
    m*r*b*(2*j+a) + d*s*b*(2*k+a) =
      b*(2*(m*r*j+d*s*k)+a) := by
  have e := phase_difference d m r s a b j k
  rw [h] at e
  simpa [sub_eq_zero] using e

theorem shifted_bezout_phase (d m r s a b j k n : ℤ)
    (h : m*r+d*s=1+n*d*m) :
    m*r*b*(2*j+a) + d*s*b*(2*k+a) -
      b*(2*(m*r*j+d*s*k)+a) = d*m*(a*b*n) := by
  rw [phase_difference, h]
  ring

theorem perturbativeCoefficient :
    (1 / 20 : ℚ) - (1151 / 1000)^2 / 60 > 1 / 40 := by
  norm_num

end Bgs.EvenCRTMidpointArithmetic

#print axioms Bgs.EvenCRTMidpointArithmetic.exact_bezout_phase
#print axioms Bgs.EvenCRTMidpointArithmetic.shifted_bezout_phase

#print axioms Bgs.EvenCRTMidpointArithmetic.perturbativeCoefficient
