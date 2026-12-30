import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic

namespace Bgs.NativeIntegerSchurZeroAtomSineEdgeFinite

/-- Universal trace-composition coefficients cancel the one-block term of the
    cumulant expansion at orders 2, 3 and 4. -/
theorem cumulantCoefficientsTwo : (1:ℚ)-1 = 0 := by norm_num

theorem cumulantCoefficientsThree : (1:ℚ)-3+2 = 0 := by norm_num

theorem cumulantCoefficientsFour : (1:ℚ)-7+12-6 = 0 := by norm_num

/-- Centering removes the linear term in the quadratic exponential expansion. -/
theorem centeredQuadratic {ι : Type*} (s : Finset ι) (w z : ι → ℝ)
    (a b c : ℝ) (hw : ∑ i ∈ s, w i=1) (hz : ∑ i ∈ s, w i*z i=0) :
    ∑ i ∈ s, w i*(a+b*z i+c*z i^2) = a+c*(∑ i ∈ s, w i*z i^2) := by
  simp only [mul_add, Finset.sum_add_distrib, ← mul_left_comm b,
    ← mul_left_comm c, ← Finset.mul_sum, hz, mul_zero, add_zero]
  rw [← Finset.sum_mul, hw, one_mul]

/-- Positive Laplace weights give a bound for the mass in every cutoff set. -/
theorem positiveCutBudget {ι : Type*} (s : Finset ι) (p w : ι → ℝ) (c : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hw : ∀ i ∈ s, c ≤ w i) :
    c*(∑ i ∈ s, p i) ≤ ∑ i ∈ s, w i*p i := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (hw i hi) (hp i hi)

/-- Exact conversion of a vertical variance coefficient to the degree-edge
    quadratic coefficient after Laplace scaling at 4πY and integration. -/
theorem edgeCoefficient (a D : ℝ) :
    (a/(2*Real.pi))^2*D^2*(4*Real.pi)^2/2=2*a^2*D^2 := by
  field_simp [Real.pi_ne_zero]
  ring

end Bgs.NativeIntegerSchurZeroAtomSineEdgeFinite
#print axioms Bgs.NativeIntegerSchurZeroAtomSineEdgeFinite.cumulantCoefficientsTwo
#print axioms Bgs.NativeIntegerSchurZeroAtomSineEdgeFinite.cumulantCoefficientsThree
#print axioms Bgs.NativeIntegerSchurZeroAtomSineEdgeFinite.cumulantCoefficientsFour
#print axioms Bgs.NativeIntegerSchurZeroAtomSineEdgeFinite.centeredQuadratic
#print axioms Bgs.NativeIntegerSchurZeroAtomSineEdgeFinite.positiveCutBudget
#print axioms Bgs.NativeIntegerSchurZeroAtomSineEdgeFinite.edgeCoefficient
