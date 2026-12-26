import Mathlib

/-!
Finite algebraic guards for unequal-clock contour alias estimates and
chronological collective comparison. The transfer, analytic contour
and signed asymptotic statements themselves are not formalized.
Uncompiled draft.
-/

open scoped BigOperators

namespace Bgs

theorem unequal_alias_low_margin :
    (1 : ℚ) - 2*(1/8) = 3/4 := by norm_num

theorem unequal_alias_high_margin :
    (4 : ℚ) - 2 = 2 := by norm_num

/-- Finite weighted conditional product: if each normalized weight
    is bounded by the same small-ball bound, integrating a second
    positive weight of mass at most one preserves that bound. -/
theorem native_prescribed_pair_weight_bound {ι : Type*}
    (s : Finset ι) (p b : ι → ℝ) (M : ℝ)
    (hM : 0 ≤ M) (hp : ∀ i ∈ s, 0 ≤ p i)
    (hb : ∀ i ∈ s, b i ≤ M)
    (hm : (∑ i ∈ s, p i) ≤ 1) :
    (∑ i ∈ s, p i*b i) ≤ M := by
  calc
    (∑ i ∈ s, p i*b i) ≤ ∑ i ∈ s, p i*M := by
      exact Finset.sum_le_sum (fun i hi => mul_le_mul_of_nonneg_left (hb i hi) (hp i hi))
    _ = (∑ i ∈ s, p i)*M := by rw [Finset.sum_mul]
    _ ≤ 1*M := mul_le_mul_of_nonneg_right hm hM
    _ = M := one_mul M

/-- A per-charge squared error of order N^-2 remains small on a
    finite library in proportion to its cardinality. -/
theorem native_collective_library_squared_bound {ι : Type*}
    (s : Finset ι) (err : ι → ℝ) (C N : ℝ)
    (h : ∀ i ∈ s, err i^2 ≤ C/N^2) :
    (∑ i ∈ s, err i^2) ≤ (s.card : ℝ)*(C/N^2) := by
  calc
    (∑ i ∈ s, err i^2) ≤ ∑ _i ∈ s, C/N^2 := Finset.sum_le_sum h
    _ = (s.card : ℝ)*(C/N^2) := by rw [Finset.sum_const, nsmul_eq_mul]

/-- Fourth-order one-step error accumulated over m=N steps is N^-1. -/
theorem native_chronological_fourth_order_margin (n : ℝ) (hn : 0 < n) :
    n*(1/n)^2 = 1/n := by
  field_simp [hn.ne'] <;> ring

/-- The nonzero initial winding correction cancels the exact
    integer closing displacement, rather than being set to zero. -/
theorem native_winding_lift_closure {A : Type*} [AddCommGroup A]
    (w0 wm c0 cm k : A) (hw : wm=w0+k) (hc : cm=c0-k) :
    wm+cm=w0+c0 := by
  rw [hw,hc]
  abel

/-- Finite positive pair smoothing mass bound given a uniform row cap. -/
theorem native_pair_smoothing_excess {ι : Type*}
    (s : Finset ι) (w r : ι → ℝ) (M mass : ℝ)
    (hM : 0 ≤ M) (hw : ∀ i ∈ s, 0 ≤ w i)
    (hr : ∀ i ∈ s, r i ≤ M) (hs : (∑ i ∈ s, w i) ≤ mass) :
    (∑ i ∈ s, w i*r i) ≤ M*mass := by
  calc
    (∑ i ∈ s, w i*r i) ≤ ∑ i ∈ s, w i*M :=
      Finset.sum_le_sum (fun i hi => mul_le_mul_of_nonneg_left (hr i hi) (hw i hi))
    _ = (∑ i ∈ s,w i)*M := by rw [Finset.sum_mul]
    _ ≤ mass*M := mul_le_mul_of_nonneg_right hs hM
    _ = M*mass := mul_comm _ _

#print axioms native_winding_lift_closure
#print axioms native_pair_smoothing_excess

#print axioms unequal_alias_low_margin
#print axioms unequal_alias_high_margin
#print axioms native_prescribed_pair_weight_bound
#print axioms native_collective_library_squared_bound
#print axioms native_chronological_fourth_order_margin

end Bgs
