import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Ring.Abs

/-!
Finite arithmetic guards for the triple crossover.
These theorems do not assert the geometric, coding, or asymptotic inputs.
-/

set_option autoImplicit false

namespace Bgs.NativeUncutTripleGuard

/-- D8: the exponent of the component size is nonnegative; replacing
the size by the square root consumes at most one extra half power. -/
theorem componentExponent {B n w a p : ℕ}
    (h : n + p < B) (h' : a ≤ w + 1) :
    n + a + p ≤ B + w ∧
      (B + w - (n + a + p)) + n + p + 2 * a ≤ B + 1 + 2 * w := by
  omega

/-- Residue of the number of triples under the even-dimer constraint. -/
theorem rankResidue {k p q : ℕ} (hk : k = 2 * p + 3 * q) :
    (k + q) % 4 = 0 ↔ p % 2 = 0 := by
  omega

/-- Local defect left after averaging the two matchings on the opened cycle. -/
noncomputable def tileDefect (x y : ℝ) : ℝ :=
  2 / 3 - (2 * x + y) / 3 - min y (max (1 - x - y) 0)

/-- G6: the bound and its complete equality classification. -/
theorem tileClassification (x y : ℝ)
    (hx : x ≤ 2 / 3) (hy : y ≤ 2 / 3) (hy0 : 0 ≤ y) :
    0 ≤ tileDefect x y ∧
      (tileDefect x y = 0 ↔ x + 2 * y = 1 ∨ (x = 2 / 3 ∧ y = 2 / 3)) := by
  unfold tileDefect
  rcases le_total (1 - x - y) 0 with h | h
  · rw [max_eq_right h, min_eq_right hy0]
    refine ⟨by linarith, ?_⟩
    constructor
    · intro he
      exact Or.inr ⟨by linarith, by linarith⟩
    · rintro (he | ⟨he, he'⟩)
      · linarith
      · linarith
  · rw [max_eq_left h]
    rcases le_total y (1 - x - y) with h' | h'
    · rw [min_eq_left h']
      refine ⟨by linarith, ?_⟩
      constructor
      · intro he
        exact Or.inl (by linarith)
      · rintro (he | ⟨he, he'⟩) <;> linarith
    · rw [min_eq_right h']
      refine ⟨by linarith, ?_⟩
      constructor
      · intro he
        exact Or.inl (by linarith)
      · rintro (he | ⟨he, he'⟩) <;> linarith

/-- On the first part of the equality set the distance contracts by two. -/
theorem equalityContraction (x y : ℝ) (h : x + 2 * y = 1) :
    2 * |y - 1 / 3| = |x - 1 / 3| := by
  rw [show x - 1 / 3 = -(2 * (y - 1 / 3)) by linarith,
      abs_neg, abs_mul, abs_of_pos (by norm_num : (0 : ℝ) < 2)]

/-- G9: saturation leaves only the endpoint alpha=1 and no long fraction. -/
theorem entropySaturation {a n : ℝ} (ha : 2 / 3 ≤ a)
    (ha' : a ≤ 1) (hn : 0 ≤ n)
    (hs : 1 / 3 ≤ (a - 2 / 3) * (1 - n) + (1 - a) / 2) :
    a = 1 ∧ n = 0 := by
  have h : 0 ≤ (a - 2 / 3) * n := mul_nonneg (sub_nonneg.mpr ha) hn
  have he : a = 1 := by nlinarith
  rw [he] at hs
  exact ⟨he, by linarith⟩

end Bgs.NativeUncutTripleGuard

#print axioms Bgs.NativeUncutTripleGuard.componentExponent
#print axioms Bgs.NativeUncutTripleGuard.rankResidue
#print axioms Bgs.NativeUncutTripleGuard.tileClassification
#print axioms Bgs.NativeUncutTripleGuard.equalityContraction
#print axioms Bgs.NativeUncutTripleGuard.entropySaturation
