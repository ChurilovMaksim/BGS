import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite algebraic guards for phase-conditioned quantum measurements.
No formal Egorov, mixing, asymptotic Gaussian, or operator trace claim. -/
namespace Bgs.EdgePhaseWindowGuard

/-- Summing a relative phase boundary error costs its coefficient only once. -/
theorem sum_bin_discrepancy {ι : Type*} (J : Finset ι) (p q : ι → ℝ)
    (a b : ℝ) (hp : ∑ j ∈ J, p j = 1)
    (hb : ∀ j ∈ J, |q j - p j| ≤ a * p j + b) :
    ∑ j ∈ J, |q j - p j| ≤ a + (J.card : ℝ) * b := by
  calc
    ∑ j ∈ J, |q j - p j| ≤ ∑ j ∈ J, (a * p j + b) := Finset.sum_le_sum hb
    _ = a + (J.card : ℝ) * b := by
      rw [Finset.sum_add_distrib, ← Finset.mul_sum, hp]
      simp

/-- Positive width remains after the Selberg minorant and a controlled error. -/
theorem critical_minorant (w e d err : ℝ) (h : (1+d)*e ≤ w)
    (he : 2*(1+d)*err ≤ d*w) :
    d*w ≤ 2*(1+d)*(w-e-err) := by
  nlinarith

/-- Finite conditional spectral variance identity. Applying this to an
eigenbasis of a compression requires the usual finite spectral theorem;
here only the exact centered-cost algebra is formalized. -/
theorem compression_variance {ι κ : Type*} (I : Finset ι) (J : Finset κ)
    (p : ι → κ → ℝ) (a : ι → ℝ) (b : κ → ℝ)
    (hmass : ∀ i ∈ I, ∑ j ∈ J, p i j = 1)
    (hmean : ∀ i ∈ I, ∑ j ∈ J, p i j * b j = a i) :
    ∑ i ∈ I, ∑ j ∈ J, p i j * (b j-a i)^2 =
       (∑ i ∈ I, ∑ j ∈ J, p i j * (b j)^2) - ∑ i ∈ I, (a i)^2 := by
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i hi
  calc
    ∑ j ∈ J, p i j * (b j - a i)^2 =
        ∑ j ∈ J, (p i j * (b j)^2 - (2 * a i) * (p i j * b j) + (a i)^2 * p i j) := by
          apply Finset.sum_congr rfl
          intro j _
          ring
    _ = (∑ j ∈ J, p i j * (b j)^2) - (a i)^2 := by
      rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum,
        hmean i hi, hmass i hi]
      ring

/-- The elementary row partition behind the leakage identity never double counts. -/
theorem internal_plus_cut {ι : Type*} [DecidableEq ι] (A D : Finset ι)
    (h : A ⊆ D) (f : ι → ℝ) :
    (∑ j ∈ A, f j) + (∑ j ∈ D \ A, f j) = ∑ j ∈ D, f j := by
  simpa [add_comm] using Finset.sum_sdiff h (f := f)

#print axioms compression_variance
#print axioms sum_bin_discrepancy
#print axioms critical_minorant
#print axioms internal_plus_cut
end Bgs.EdgePhaseWindowGuard
