import Mathlib
import Bgs.AnalyticLabelPartition

/-! Exact finite coarse-graining of observation probabilities. The annular
spectral set estimate and pressure-zero geometry are not formalized. -/
set_option autoImplicit false
open Finset
open scoped BigOperators
namespace Bgs.NativeCoarseBinPartition

theorem grouped_mass {I B : Type*} [Fintype B] [DecidableEq B]
    (s : Finset I) (f : I → B) (p : I → ℝ) :
    (∑ b : B, ∑ i ∈ s.filter (fun i => f i = b), p i) = ∑ i ∈ s, p i := by
  classical
  exact Finset.sum_fiberwise s f p

theorem grouped_nonneg {I B : Type*} [DecidableEq B]
    (s : Finset I) (f : I → B) (p : I → ℝ) (hp : ∀ i ∈ s, 0 ≤ p i) (b : B) :
    0 ≤ ∑ i ∈ s.filter (fun i => f i = b), p i := by
  classical
  exact Finset.sum_nonneg fun i hi => hp i (Finset.mem_filter.mp hi).1

#print axioms grouped_mass
#print axioms grouped_nonneg
end Bgs.NativeCoarseBinPartition
