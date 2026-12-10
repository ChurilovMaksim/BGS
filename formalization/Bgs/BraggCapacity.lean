import Mathlib.Analysis.InnerProductSpace.Orthonormal
import Mathlib.Tactic

/-! Finite Hilbert-space kernel of the coherent Bragg budget.
The limiting and stationary measure arguments are not encoded here. -/

open scoped BigOperators
open ComplexInnerProductSpace

namespace Bgs.BraggCapacity

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
variable {ι : Type*} {v : ι → E}

/-- A finite family of distinct orthonormal modes shares one squared-norm budget. -/
theorem finite_mode_budget (hv : Orthonormal ℂ v) (s : Finset ι) (x : E) :
    ∑ i ∈ s, ‖inner ℂ (v i) x‖ ^ 2 ≤ ‖x‖ ^ 2 :=
  hv.sum_inner_products_le x

/-- A positive height threshold turns the same budget into a cardinality bound. -/
theorem threshold_count_budget (hv : Orthonormal ℂ v) (s : Finset ι) (x : E)
    {δ : ℝ} (hδ : 0 ≤ δ) (h : ∀ i ∈ s, δ ≤ ‖inner ℂ (v i) x‖) :
    (s.card : ℝ) * δ ^ 2 ≤ ‖x‖ ^ 2 := by
  calc
    (s.card : ℝ) * δ ^ 2 = ∑ _i ∈ s, δ ^ 2 := by rw [Finset.sum_const, nsmul_eq_mul]
    _ ≤ ∑ i ∈ s, ‖inner ℂ (v i) x‖ ^ 2 := Finset.sum_le_sum fun i hi => by
      have hh := h i hi
      have hn : 0 ≤ ‖inner ℂ (v i) x‖ := norm_nonneg _
      nlinarith
    _ ≤ ‖x‖ ^ 2 := finite_mode_budget hv s x

#print axioms finite_mode_budget
#print axioms threshold_count_budget

end Bgs.BraggCapacity
