import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Bgs.NativeBalancedMoments

/-- Twice the count of actual positive-cycle vertices in T, less its
internal positive edges, bounds the incident positive candidates. -/
theorem conflicts_le_twelve (s a d : ℕ) (hs : s≤8) (ha : 3≤a)
    (h : d+1+a≤2*s) : d≤12 := by omega

/-- The selected color contains at least a twelfth of all unpinned
candidates after at most two plus-cycle edges per time pin are lost. -/
theorem twelve_color_pinned (d removed col h : ℕ)
    (hr : removed≤2*h) (hc : d≤12*col+removed) : d≤12*col+2*h := by omega

/-- Cauchy in the two different coefficient arrays, after taking absolute
values. One positive repeat estimate is required on each separate list. -/
theorem mixed_coefficient_cauchy {ι : Type*} (s : Finset ι) (a b : ι→ℝ) :
    (∑ i∈s,a i * b i)^2 ≤ (∑ i∈s,a i^2)*(∑ i∈s,b i^2) :=
  Finset.sum_mul_sq_le_sq_mul_sq s a b

/-- The smaller product of rooted cycle lengths is compatible with the
geometric-mean trace normalization without a comparable-length assumption. -/
theorem minimum_sq_le_product (a b : ℝ) (ha : 0≤a) (hb : 0≤b) :
    (min a b)^2 ≤ a*b := by
  rcases le_total a b with h|h
  · rw [min_eq_left h,pow_two]
    exact mul_le_mul_of_nonneg_left h ha
  · rw [min_eq_right h,pow_two]
    exact mul_le_mul_of_nonneg_right h hb

/-- Identical clock indices in an independent diffuse-time sampling have
precisely the squared-weight mass. -/
theorem equal_clock_mass {ι : Type*} [DecidableEq ι] (s : Finset ι) (w : ι→ℝ) :
    (∑ i∈s, ∑ j∈s, if i=j then w i*w j else 0) = ∑ i∈s, (w i)^2 := by
  apply Finset.sum_congr rfl
  intro i hi
  simp [hi,pow_two]

end Bgs.NativeBalancedMoments

#print axioms Bgs.NativeBalancedMoments.conflicts_le_twelve
#print axioms Bgs.NativeBalancedMoments.twelve_color_pinned
#print axioms Bgs.NativeBalancedMoments.mixed_coefficient_cauchy
#print axioms Bgs.NativeBalancedMoments.minimum_sq_le_product
#print axioms Bgs.NativeBalancedMoments.equal_clock_mass
