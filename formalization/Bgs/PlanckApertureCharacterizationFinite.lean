import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic
/- Finite weighted-sum, scalar-subtraction, support, and two-test interfaces.
   The theta estimates, graph argument and asymptotic free law are analytic, not claimed formalized. -/
namespace Bgs.PlanckApertureCharacterizationFinite
open BigOperators
section Finite
variable {ι κ : Type*} [Fintype ι] [Fintype κ]
theorem finite_signed_dc (q : ι → ℚ) (b : κ → ℚ) (x : κ → ι → ℚ) (a c : ℚ)
  (h : ∀ i, ∑ j : κ, x j i = 1) :
  (∑ i : ι, ∑ j : κ, q i * (a*b j-c) * x j i)
    = a*(∑ i : ι, ∑ j : κ, q i * b j * x j i)-c*(∑ i : ι, q i) := by
  simp_rw [mul_sub, sub_mul, Finset.sum_sub_distrib]
  congr 1
  · rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i hi
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro j hj
    ring
  · rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i hi
    calc
      (∑ j : κ, q i * c * x j i) = q i * c * (∑ j : κ, x j i) := by rw [Finset.mul_sum]
      _ = c * q i := by rw [h]; ring
omit [Fintype ι] in
theorem finite_support_lower (s : Finset ι) (x w : ι → ℚ) (a : ℚ)
  (hx : ∀ i, 0 ≤ x i) (hw : ∀ i ∈ s, a ≤ w i) :
  a*(∑ i ∈ s, x i) ≤ ∑ i ∈ s, w i*x i := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum (fun i hi => mul_le_mul_of_nonneg_right (hw i hi) (hx i))
omit [Fintype ι] in
theorem finite_support_tail_upper (s : Finset ι) (x w : ι → ℚ) (a : ℚ)
  (hx : ∀ i, 0 ≤ x i) (hw : ∀ i ∈ s, w i ≤ a) :
  (∑ i ∈ s, w i*x i) ≤ a*(∑ i ∈ s, x i) := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum (fun i hi => mul_le_mul_of_nonneg_right (hw i hi) (hx i))
theorem finite_left_convolution_reindex [DecidableEq ι] (f : ι → ℚ) (p : ι → ι → ℚ)
 (g : ι → ι → ℚ) :
  (∑ d : ι, ∑ k : ι, f k * (p d k * g d k))
    = ∑ k : ι, f k*(∑ d : ι, p d k * g d k) := by
  rw [Finset.sum_comm]
  simp_rw [Finset.mul_sum]
end Finite
theorem first_probe_dc (a c e : ℚ) (h : a = c/2-e) : c = 2*(a+e) := by linarith
theorem wick_cross_upper (b d f : ℚ) (h : |b-d| ≤ 2*f) : d ≤ |b|+2*f := by
  have h1 := (abs_le.mp h).1
  have h2 := le_abs_self b
  linarith
theorem wick_cross_lower (b d f : ℚ) (h : |b-d| ≤ 2*f) : -d ≤ |b|+2*f := by
  have h1 := (abs_le.mp h).2
  have h2 := neg_le_abs b
  linarith
theorem two_tests_bound (a b c d f e : ℚ) (h1 : c = 2*(a+e))
  (h2 : f ≤ c+e) (h3 : d ≤ |b|+2*f) : d ≤ |b|+4*|a|+6*e := by
  have hh := le_abs_self a
  linarith
theorem mixed_aperture_cauchy_support (lhs ret same w c : ℚ)
  (ha : 0 ≤ lhs) (hw : 0 ≤ w)
  (hc : 0 ≤ c) (h1 : c*w ≤ lhs) (h2 : lhs^2 ≤ ret*same) :
  (c*w)^2 ≤ ret*same := by
  calc
    (c*w)^2 ≤ lhs^2 := by
      rw [pow_two, pow_two]
      exact mul_le_mul h1 h1 (mul_nonneg hc hw) ha
    _ ≤ ret*same := h2
theorem omitted_dc_identity (p : ℚ) (n : ℚ) : (p*p)/n=p^2/n := by ring
#print axioms finite_signed_dc
#print axioms finite_support_lower
#print axioms finite_support_tail_upper
#print axioms finite_left_convolution_reindex
#print axioms first_probe_dc
#print axioms wick_cross_upper
#print axioms wick_cross_lower
#print axioms two_tests_bound
#print axioms mixed_aperture_cauchy_support
#print axioms omitted_dc_identity
end Bgs.PlanckApertureCharacterizationFinite
