import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Module.Submodule.Basic
import Mathlib.Algebra.Module.Pi
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Tactic.Linarith

/-! Abstract positive-linear-functional form of the sublevel rearrangement
used to bound capped spectral counts. No spectral identities are formalized. -/
namespace Bgs.CapSublevelPrinciple

variable {α : Type*}

theorem weightedSublevel (D : Submodule ℝ (α → ℝ)) (L : D →ₗ[ℝ] ℝ)
    (hL : ∀ u : D, (∀ x, 0 ≤ u.val x) → 0 ≤ L u)
    (f g fw gw : D) (w : α → ℝ) (c : ℝ) (A : Set α) [DecidablePred (· ∈ A)]
    (hmass : L f = L g)
    (hf : ∀ x, 0 ≤ f.val x ∧ f.val x ≤ 1)
    (hg : ∀ x, g.val x = if x ∈ A then 1 else 0)
    (hfw : ∀ x, fw.val x = f.val x * w x)
    (hgw : ∀ x, gw.val x = g.val x * w x)
    (hin : ∀ x ∈ A, w x ≤ c)
    (hout : ∀ x ∉ A, c ≤ w x) :
    L gw ≤ L fw := by
  classical
  have hp : ∀ x, 0 ≤ ((fw - gw) - c • (f - g) : D).val x := by
    intro x
    change 0 ≤ (fw.val x - gw.val x) - c * (f.val x - g.val x)
    rw [hfw, hgw, hg]
    by_cases hx : x ∈ A
    · simp only [if_pos hx]
      have h := mul_nonneg (sub_nonneg.mpr (hf x).2) (sub_nonneg.mpr (hin x hx))
      nlinarith
    · simp only [if_neg hx]
      have h := mul_nonneg (hf x).1 (sub_nonneg.mpr (hout x hx))
      nlinarith
  have hh := hL ((fw - gw) - c • (f - g)) hp
  simp only [map_sub, map_smul, smul_eq_mul, hmass, sub_self, mul_zero, sub_zero] at hh
  exact sub_nonneg.mp hh

end Bgs.CapSublevelPrinciple

#print axioms Bgs.CapSublevelPrinciple.weightedSublevel
