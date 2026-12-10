import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Tactic.Ring

namespace Bgs.SingleStateReadout

theorem union_indicator (P Q : Prop) [Decidable P] [Decidable Q] :
    (if P ∨ Q then (1:ℤ) else 0) =
    (if P then 1 else 0)+(if Q then 1 else 0)-
    (if P ∧ Q then 1 else 0) := by
  by_cases hp : P <;> by_cases hq : Q <;> simp [hp,hq]

/-- The two phase pairings double-count exactly the all-equal-coordinate case. -/
theorem fourth_matching {ι : Type*} [DecidableEq ι] (i j k l : ι) :
    (if (i=k ∧ j=l) ∨ (i=l ∧ j=k) then (1:ℤ) else 0) =
    (if i=k ∧ j=l then 1 else 0)+(if i=l ∧ j=k then 1 else 0)-
    (if i=j ∧ j=k ∧ k=l then 1 else 0) := by
  have he : (i=j ∧ j=k ∧ k=l) ↔ ((i=k ∧ j=l) ∧ (i=l ∧ j=k)) := by
    constructor
    · rintro ⟨rfl,rfl,rfl⟩
      simp
    · rintro ⟨⟨hik, _⟩, ⟨hil,hjk⟩⟩
      exact ⟨hik.trans hjk.symm,hjk,hik.symm.trans hil⟩
  simp only [he]
  exact union_indicator _ _

/-- Row collision covariance gives the exact +2 zero-gap correction after
putting back the missing diagonal, even when two distinct labels coincide. -/
theorem diagonal_bias (allPairs sameLabel qContact : ℝ) :
    (allPairs+sameLabel-qContact)-2*sameLabel =
         (allPairs-sameLabel)-qContact := by ring

/-- Nonnegative Gram quadratic form, used for the row contact matrix PPᵀ. -/
theorem square_channel {ι κ : Type*} (s : Finset ι) (t : Finset κ)
    (p : ι → κ → ℝ) (z : ι → ℝ) :
    0 ≤ ∑ k ∈ t, (∑ j ∈ s, p j k * z j)^2 := by
  exact Finset.sum_nonneg (fun _ _ => sq_nonneg _)

/-- Finite peak times total degree bound behind the torus-Poincaré argument. -/
theorem degree_budget {ι : Type*} (s : Finset ι) (d : ι → ℝ) (B : ℝ)
    (hd : ∀ i ∈ s, 0 ≤ d i) (hB : ∀ i ∈ s, d i ≤ B) :
    ∑ i ∈ s, (d i)^2 ≤ B * (∑ i ∈ s, d i) := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum (fun i hi => by
    rw [sq]; exact mul_le_mul_of_nonneg_right (hB i hi) (hd i hi))

/-- The precise finite top-moment absorption used when a high occupancy
prevents an a priori assumption on order r+1. -/
theorem top_moment_absorption {ι : Type*} (s : Finset ι)
    (b : ι → ℝ) (K : ℝ) (r k : ℕ) (hb : ∀ i ∈ s, 0 ≤ b i)
    (hk : ∀ i ∈ s, b i^k ≤ K) :
    ∑ i ∈ s, b i^(r+k) ≤ K * ∑ i ∈ s, b i^r := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  rw [pow_add,mul_comm (b i ^ r)]
  exact mul_le_mul_of_nonneg_right (hk i hi) (pow_nonneg (hb i hi) _)

end Bgs.SingleStateReadout
#print axioms Bgs.SingleStateReadout.fourth_matching
#print axioms Bgs.SingleStateReadout.diagonal_bias
#print axioms Bgs.SingleStateReadout.square_channel
#print axioms Bgs.SingleStateReadout.degree_budget
#print axioms Bgs.SingleStateReadout.top_moment_absorption
