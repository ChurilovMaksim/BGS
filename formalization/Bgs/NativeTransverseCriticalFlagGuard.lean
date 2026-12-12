import Mathlib

/-!
Finite algebra behind the two-basis dyadic critical defect.
The inequalities a ≤ r and b ≤ r are inputs from independence.
No Gaussian integration or logarithmic asymptotic is formalized here.
-/

set_option autoImplicit false

namespace Bgs.NativeTransverseCriticalFlagGuard

theorem defect_decomposition (t r a b : ℝ) :
    r - t * a - (1 - t) * b = t * (r - a) + (1 - t) * (r - b) := by
  ring

theorem defect_nonnegative {t r a b : ℝ} (ht : 0 ≤ t) (ht' : t ≤ 1)
    (ha : a ≤ r) (hb : b ≤ r) :
    0 ≤ r - t * a - (1 - t) * b := by
  rw [defect_decomposition]
  exact add_nonneg (mul_nonneg ht (sub_nonneg.mpr ha))
    (mul_nonneg (sub_nonneg.mpr ht') (sub_nonneg.mpr hb))

theorem defect_zero_iff {t r a b : ℝ} (ht : 0 < t) (ht' : t < 1)
    (ha : a ≤ r) (hb : b ≤ r) :
    r - t * a - (1 - t) * b = 0 ↔ a = r ∧ b = r := by
  rw [defect_decomposition]
  constructor
  · intro h
    have h₁ : 0 ≤ t * (r - a) := mul_nonneg ht.le (sub_nonneg.mpr ha)
    have h₂ : 0 ≤ (1 - t) * (r - b) :=
      mul_nonneg (sub_nonneg.mpr ht'.le) (sub_nonneg.mpr hb)
    have h₃ : t * (r - a) = 0 := by linarith
    have h₄ : (1 - t) * (r - b) = 0 := by linarith
    constructor
    · rcases mul_eq_zero.mp h₃ with h₅ | h₅ <;> linarith
    · rcases mul_eq_zero.mp h₄ with h₅ | h₅ <;> linarith
  · rintro ⟨rfl, rfl⟩
    ring

theorem defect_gap {t : ℝ} (ht : 0 ≤ t) (ht' : t ≤ 1)
    {r a b : ℝ} (ha : a ≤ r) (hb : b ≤ r)
    (hgap : a + 1 ≤ r ∨ b + 1 ≤ r) :
    min t (1 - t) ≤ r - t * a - (1 - t) * b := by
  rw [defect_decomposition]
  rcases hgap with hgap | hgap
  · have h₁ : 1 ≤ r - a := by linarith
    have h₂ : 0 ≤ (1 - t) * (r - b) :=
      mul_nonneg (sub_nonneg.mpr ht') (sub_nonneg.mpr hb)
    have h₃ := mul_le_mul_of_nonneg_left h₁ ht
    calc
      min t (1 - t) ≤ t := min_le_left _ _
      _ ≤ t * (r - a) + (1 - t) * (r - b) := by linarith
  · have h₁ : 1 ≤ r - b := by linarith
    have h₂ : 0 ≤ t * (r - a) := mul_nonneg ht (sub_nonneg.mpr ha)
    have h₃ := mul_le_mul_of_nonneg_left h₁ (sub_nonneg.mpr ht')
    calc
      min t (1 - t) ≤ 1 - t := min_le_right _ _
      _ ≤ t * (r - a) + (1 - t) * (r - b) := by linarith

end Bgs.NativeTransverseCriticalFlagGuard

#print axioms Bgs.NativeTransverseCriticalFlagGuard.defect_decomposition
#print axioms Bgs.NativeTransverseCriticalFlagGuard.defect_nonnegative
#print axioms Bgs.NativeTransverseCriticalFlagGuard.defect_zero_iff
#print axioms Bgs.NativeTransverseCriticalFlagGuard.defect_gap
