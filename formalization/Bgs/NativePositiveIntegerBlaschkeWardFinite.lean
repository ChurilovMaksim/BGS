import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic

namespace Bgs.NativePositiveIntegerBlaschkeWardFinite

/-- The conditional cubic Jensen gap after removing its linear term. -/
theorem cubicConditionalGap (x g : ℝ) :
    x^3-g^3-3*g^2*(x-g)=(x-g)^2*(x+2*g) := by ring

theorem cubicFloor (x g : ℝ) (hx : 0 ≤ x) (hg : 0 ≤ g) :
    0 ≤ x^3-g^3-3*g^2*(x-g) := by
  rw [cubicConditionalGap]
  positivity

theorem cubicControlsSquare (x g c : ℝ) (hx : 0 ≤ x) (_hc : 0 ≤ c) (hg : c ≤ g) :
    2*c*(x-g)^2 ≤ x^3-g^3-3*g^2*(x-g) := by
  rw [cubicConditionalGap]
  have h : 2*c ≤ x+2*g := by linarith
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (sq_nonneg (x-g))]

/-- Third Fourier degree moment equals the squared occupation moment plus lower moments. -/
theorem squaredPositions (k : ℕ) :
    6 * (∑ i ∈ Finset.range k, (i : ℚ)^2) = (k : ℚ)*((k : ℚ)-1)*(2*(k : ℚ)-1) := by
  induction k with
  | zero => norm_num
  | succ k ih =>
    rw [Finset.sum_range_succ, mul_add, ih]
    push_cast
    ring

/-- Mixed third moments are obtained from positive integer lists via polarization. -/
theorem mixedCubic (x y z : ℝ) :
    (x+y+z)^3-(x+y)^3-(x+z)^3-(y+z)^3+x^3+y^3+z^3=6*x*y*z := by ring

/-- The nonnegative Fourier-support obstruction in the finite harmonic proof. -/
theorem nonnegativeSupport {ι : Type*} (s : Finset ι) (w z : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i)
    (hzero : ∑ i ∈ s, (|z i|-z i)*w i = 0)
    (i : ι) (hi : i ∈ s) (hneg : z i < 0) : w i = 0 := by
  have hnon : ∀ j ∈ s, 0 ≤ (|z j|-z j)*w j := by
    intro j hj
    exact mul_nonneg (sub_nonneg.mpr (le_abs_self _)) (hw j hj)
  have hterm : (|z i|-z i)*w i = 0 := (Finset.sum_eq_zero_iff_of_nonneg hnon).mp hzero i hi
  have hp : 0 < |z i|-z i := by rw [abs_of_neg hneg]; linarith
  exact (mul_eq_zero.mp hterm).resolve_left hp.ne'

/-- Subtracting the clock cubic zero-mode yields exactly its radial deficit. -/
theorem clockCubic (R : ℚ) (h : 1-R^2 ≠ 0) :
    (1+4*R^2+R^4)/(1-R^2)^2=1+6*R^2/(1-R^2)^2 := by
  field_simp
  ring

end Bgs.NativePositiveIntegerBlaschkeWardFinite
#print axioms Bgs.NativePositiveIntegerBlaschkeWardFinite.cubicConditionalGap
#print axioms Bgs.NativePositiveIntegerBlaschkeWardFinite.cubicFloor
#print axioms Bgs.NativePositiveIntegerBlaschkeWardFinite.cubicControlsSquare
#print axioms Bgs.NativePositiveIntegerBlaschkeWardFinite.squaredPositions
#print axioms Bgs.NativePositiveIntegerBlaschkeWardFinite.mixedCubic
#print axioms Bgs.NativePositiveIntegerBlaschkeWardFinite.nonnegativeSupport
#print axioms Bgs.NativePositiveIntegerBlaschkeWardFinite.clockCubic
