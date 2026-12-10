import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Universal tensor-fidelity and two-branch rounding estimates. These do not
formalize data processing, the Gibbs code, or a many-copy Gaussian theorem. -/
namespace Bgs.EdgeCopyClock

theorem tensor_overlap_loss {z : ℝ} (h0 : 0 ≤ z) (h1 : z ≤ 1) (m : ℕ) :
    1-z^m ≤ (m : ℝ)*(1-z) := by
  induction m with
  | zero => simp
  | succ m ih =>
    have hz : z^m ≤ 1 := pow_le_one₀ h0 h1
    have hh := mul_le_mul_of_nonneg_right hz (sub_nonneg.mpr h1)
    rw [pow_succ, Nat.cast_succ]
    nlinarith [hh]

theorem tensor_overlap_cap {z : ℝ} (h0 : 0 ≤ z) (h1 : z ≤ 1) (m : ℕ) :
    0 ≤ 1-z^m ∧ 1-z^m ≤ min 1 ((m:ℝ)*(1-z)) := by
  have hp := pow_nonneg h0 m
  have hl := pow_le_one₀ h0 h1 (n:=m)
  exact ⟨sub_nonneg.mpr hl, le_min (by linarith) (tensor_overlap_loss h0 h1 m)⟩

theorem independent_and_shared_variance_budget (a b : ℝ) : a+b ≤ 2*max a b := by
  linarith [le_max_left a b, le_max_right a b]

/-- At scale eps=s² a large jump δ>s is harmless in mean because a cylinder
of relative radius eps touches an eps/δ grid-boundary fraction. -/
theorem transition_branches {δ s : ℝ} (hδ : 0<δ) (hs : 0≤s) :
    (δ ≤ s ∧ δ+s^2 ≤ s+s^2) ∨ (s<δ ∧ s^2 / δ ≤ s) := by
  rcases le_or_gt δ s with hc | hc
  · exact Or.inl ⟨hc, by linarith⟩
  · apply Or.inr
    refine ⟨hc, (div_le_iff₀ hδ).mpr ?_⟩
    nlinarith [mul_nonneg hs (sub_nonneg.mpr (le_of_lt hc))]

theorem torus_grid_tube (q : ℝ) : 1-(1-q)^2 ≤ 2*q := by
  nlinarith [sq_nonneg q]

/-- Integer checks in the native N=257, L=16 tent: S and the rational
momentum attenuation (S-L)²/S². -/
theorem native_257 :
    3*(2736:Nat)=2*16^3+16 ∧
    (2736-16)^2*29241=(2736:Nat)^2*28900 ∧
    (16^5-16:Nat) = 15*69904 := by decide

#print axioms tensor_overlap_loss
#print axioms tensor_overlap_cap
#print axioms independent_and_shared_variance_budget
#print axioms transition_branches
#print axioms torus_grid_tube
#print axioms native_257
end Bgs.EdgeCopyClock
