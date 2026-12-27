module
public import Bgs.Mathlib.TraceMobiusGeneral
@[expose] public section

/-! Finite algebraic part of TRACE-002/003. The Poisson summation,
periodization and Schwartz approximation are separate analytic inputs. -/
open Finset BigOperators

namespace Bgs.Mathlib
open Classical

/-- Once the finite Fourier expansion is available, replace each distinct
index coefficient by its exact cycle trace expression. -/
theorem finite_weighted_trace_cycle {N k : ℕ} (x : Fin N → ℝ)
    {ι : Type*} (s : Finset ι) (w : ι → ℂ) (m : ι → Fin k → ℤ) :
    (∑ i ∈ s, w i * distinctSum x (m i)) =
      ∑ i ∈ s, w i *
      (∑ σ : Equiv.Perm (Fin k), ((Equiv.Perm.sign σ : ℤ) : ℂ) *
        ∏ q : CycleClass σ,
          traceZ x (∑ a ∈ univ.filter (fun a => (Quotient.mk _ a : CycleClass σ) = q), m i a)) := by
  classical
  apply sum_congr rfl
  intro i _
  rw [distinctSum_cycle_formula]

/-- No positivity of test Fourier coefficients is required: signed
contraction is bounded by the absolute coefficient sum. -/
theorem finite_weighted_trace_discrepancy {ι : Type*} (s : Finset ι)
    (w a b : ι → ℂ) :
    ‖(∑ i ∈ s, w i * a i) - (∑ i ∈ s, w i * b i)‖ ≤
      ∑ i ∈ s, ‖w i‖ * ‖a i - b i‖ := by
  rw [← Finset.sum_sub_distrib]
  calc
    ‖∑ i ∈ s, (w i * a i - w i * b i)‖ ≤
        ∑ i ∈ s, ‖w i * a i - w i * b i‖ := norm_sum_le _ _
    _ = ∑ i ∈ s, ‖w i‖ * ‖a i - b i‖ := by
      apply sum_congr rfl
      intro i _
      rw [← mul_sub, norm_mul]

/-- Given an explicit support-cardinality bound, uniform coefficient
estimates suffice for the weighted absolute bound. -/
theorem finite_weighted_trace_uniform_bound {ι : Type*} (s : Finset ι)
    (w a b : ι → ℂ) (W D : ℝ)
    (hW : 0 ≤ W) (hw : ∀ i ∈ s, ‖w i‖ ≤ W)
    (hd : ∀ i ∈ s, ‖a i - b i‖ ≤ D) :
    ‖(∑ i ∈ s, w i * a i) - (∑ i ∈ s, w i * b i)‖ ≤
      (s.card : ℝ) * (W * D) := by
  apply (finite_weighted_trace_discrepancy s w a b).trans
  calc
    (∑ i ∈ s, ‖w i‖ * ‖a i - b i‖) ≤ ∑ _i ∈ s, W * D :=
      sum_le_sum fun i hi => mul_le_mul (hw i hi) (hd i hi) (norm_nonneg _) hW
    _ = (s.card : ℝ) * (W * D) := by rw [sum_const, nsmul_eq_mul]

#print axioms finite_weighted_trace_cycle
#print axioms finite_weighted_trace_discrepancy
#print axioms finite_weighted_trace_uniform_bound
end Bgs.Mathlib
