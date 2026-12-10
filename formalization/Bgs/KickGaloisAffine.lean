import Mathlib.Algebra.Ring.Equiv
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Rat.Cast.CharZero
import Mathlib.Logic.Equiv.Basic
import Mathlib.Tactic.Ring

/-! The structural step translating full Galois permutation symmetry into
affine rational independence of the roots. No modular/frequency assumption
is hidden: injectivity and realizability of the individual transpositions
by field automorphisms are explicit hypotheses. -/

namespace Bgs.KickGaloisAffine

open Finset
open scoped BigOperators

variable {ι K : Type*} [Fintype ι] [DecidableEq ι] [Field K]

private theorem split_sum (i j : ι) (h : i ≠ j) (f : ι → K) :
    ∑ k, f k = (f i + f j) + ∑ k ∈ (univ.erase i).erase j, f k := by
  calc
    _ = f i + ∑ k ∈ univ.erase i, f k := (univ.add_sum_erase f (mem_univ i)).symm
    _ = f i + (f j + ∑ k ∈ (univ.erase i).erase j, f k) := by
      rw [(univ.erase i).add_sum_erase f (mem_erase.mpr ⟨h.symm, mem_univ j⟩)]
    _ = _ := (add_assoc ..).symm

/-- Two distinct roots cannot carry different coefficients of a relation
invariant under their transposition. -/
theorem equal_coeff_of_swap (a q : ι → K) (ha : Function.Injective a)
    (i j : ι) (h : ∑ k, q k * a ((Equiv.swap i j) k) = ∑ k, q k * a k) :
    q i = q j := by
  by_cases hij : i = j
  · rw [hij]
  have hr : (∑ k ∈ (univ.erase i).erase j, q k * a ((Equiv.swap i j) k)) =
      ∑ k ∈ (univ.erase i).erase j, q k * a k := by
    apply sum_congr rfl
    intro k hk
    have h₁ := (mem_erase.mp (mem_erase.mp hk).2).1
    have h₂ := (mem_erase.mp hk).1
    rw [Equiv.swap_apply_of_ne_of_ne h₁ h₂]
  rw [split_sum i j hij (fun k ↦ q k * a ((Equiv.swap i j) k)),
    split_sum i j hij (fun k ↦ q k * a k)] at h
  simp only [Equiv.swap_apply_left, Equiv.swap_apply_right, hr, add_left_inj] at h
  have prod : (q i - q j) * (a i - a j) = 0 := by
    calc
      _ = (q i*a i + q j*a j) - (q i*a j + q j*a i) := by ring
      _ = 0 := sub_eq_zero.mpr h.symm
  exact sub_eq_zero.mp <| (mul_eq_zero.mp prod).resolve_right (sub_ne_zero.mpr (ha.ne hij))

variable [CharZero K]

/-- Every rational relation among roots realizing all transpositions has
constant coefficients. The coefficient argument is valid also when the
sum of all roots vanishes. -/
theorem relations_constant (a : ι → K) (ha : Function.Injective a)
    (perms : ∀ i j : ι, ∃ σ : K ≃+* K, ∀ k, σ (a k) = a ((Equiv.swap i j) k))
    (q : ι → ℚ) (hq : ∑ k, (q k : K) * a k = 0) : ∀ i j, q i = q j := by
  intro i j
  obtain ⟨σ, hσ⟩ := perms i j
  have eqn := congrArg σ hq
  simp only [map_sum, map_mul, map_ratCast, map_zero, hσ] at eqn
  have hcast := equal_coeff_of_swap a (fun k ↦ (q k : K)) ha i j (eqn.trans hq.symm)
  exact_mod_cast hcast

/-- All equal-degree multiset sums of these roots are distinct: a rational
relation of coefficient sum zero is termwise trivial. -/
theorem affine_independent (a : ι → K) (ha : Function.Injective a)
    (perms : ∀ i j : ι, ∃ σ : K ≃+* K, ∀ k, σ (a k) = a ((Equiv.swap i j) k))
    (q : ι → ℚ) (hq : ∑ k, (q k : K) * a k = 0) (h0 : ∑ k, q k = 0) :
    ∀ i, q i = 0 := by
  intro i
  have hconst := relations_constant a ha perms q hq
  have eqn : (Fintype.card ι : ℚ) * q i = 0 := by
    calc
      _ = ∑ _ : ι, q i := by simp
      _ = ∑ k, q k := sum_congr rfl (fun k _ ↦ hconst i k)
      _ = 0 := h0
  have hn : (Fintype.card ι : ℚ) ≠ 0 := by
    exact_mod_cast Nat.ne_of_gt (@Fintype.card_pos _ _ ⟨i⟩)
  exact (mul_eq_zero.mp eqn).resolve_left hn

#print axioms relations_constant
#print axioms affine_independent

end Bgs.KickGaloisAffine
