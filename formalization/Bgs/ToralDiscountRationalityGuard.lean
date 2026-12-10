import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic

/-! Algebraic checks for the discount-denominator and exact cubic pole.
The dynamical resonance, orbit, and rational summation proofs are separate. -/

namespace Bgs.ToralDiscountRationalityGuard

theorem one_sub_pow_dvd_common {R : Type*} [Ring R]
    (x : R) {k M : ℕ} (hk : k ∣ M) :
    1 - x ^ k ∣ 1 - x ^ M := by
  obtain ⟨j,rfl⟩ := hk
  simpa only [pow_mul] using one_sub_dvd_one_sub_pow (x ^ k) j

def cubicNumerator (z : ℂ) : ℂ :=
  95*z^6 + 54*z^5 + 94*z^4 + 72*z^3 + 58*z^2 + 18*z + 5

def cubicRegularDenominator (z : ℂ) : ℂ :=
  16 * (1-z)^4 * (1+z)^2 * (1+z+z^2)^2

theorem cubic_after_cancelling_at_I :
    cubicNumerator Complex.I = (27 / 64 : ℂ) * Complex.I *
      cubicRegularDenominator Complex.I := by
  apply Complex.ext
  · norm_num [cubicNumerator, cubicRegularDenominator, pow_succ,
      Complex.mul_re, Complex.mul_im, Complex.I_re, Complex.I_im, Complex.add_re,
      Complex.add_im, Complex.sub_re, Complex.sub_im]
  · norm_num [cubicNumerator, cubicRegularDenominator, pow_succ,
      Complex.mul_re, Complex.mul_im, Complex.I_re, Complex.I_im, Complex.add_re,
      Complex.add_im, Complex.sub_re, Complex.sub_im]

theorem cubic_cancellation_not_removable_at_I :
    cubicNumerator Complex.I ≠ 0 := by
  intro h
  have hh := congrArg Complex.re h
  norm_num [cubicNumerator, pow_succ, Complex.mul_re, Complex.mul_im,
    Complex.I_re, Complex.I_im, Complex.add_re, Complex.add_im] at hh

#print axioms one_sub_pow_dvd_common
#print axioms cubic_after_cancelling_at_I
#print axioms cubic_cancellation_not_removable_at_I
end Bgs.ToralDiscountRationalityGuard
