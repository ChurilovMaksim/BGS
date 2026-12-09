import Lean

/-!
# Antipodal winding sources on the positive Pell grid

These are integer identities for the actual *linear label* of the two opposite
winding sources. The coordinates here are multiplied by the common denominator
`2*b`. This file does not formalize the nonlinear action, the real-source
Green comparison, pressure, or the physical pair law.
-/

namespace Bgs.PellAntipodalSourceArithmetic

/-- Apply `S^(2r)-I` to the numerator `(a,-b)` of the first source. -/
theorem first_source_numerator (a b : Int) (hp : a * a - 2 * b * b = 1) :
    (a * a + 2 * b * b - 1) * a + (4 * a * b) * (-b) = 0 ∧
    (2 * a * b) * a + (a * a + 2 * b * b - 1) * (-b) = 2 * b := by
  constructor <;> grind

/-- Advancing the first source by the antipodal time gives numerator `(1,0)`. -/
theorem antipodal_source_numerator (a b : Int) (hp : a * a - 2 * b * b = 1) :
    a * a + (2 * b) * (-b) = 1 ∧ b * a + a * (-b) = 0 := by
  constructor <;> grind

/-- Explicit Bézout certificate for multiplication by `a` on the horizontal grid. -/
theorem horizontal_multiplier_inverse (a b : Int) (hp : a * a - 2 * b * b = 1) :
    a * a = 1 + (2 * b) * b := by
  grind

/-- Translation along the first winding source preserves the vertical mark modulo 4*b. -/
theorem vertical_mark_invariance (A b X Y u : Int) :
    (Y - 2 * b * u) + 2 * b * (X + (2 * A + 1) * u) - (Y + 2 * b * X) =
      (4 * b) * (A * u) := by
  grind

/-- The odd-index Pell coefficients remain congruent to two modulo four. -/
theorem odd_index_coefficient (b : Nat → Int) (h0 : b 0 = 2) (h1 : b 1 = 70)
    (hrec : ∀ n : Nat, b (n + 2) = 34 * b (n + 1) - b n) :
    ∀ n : Nat, ∃ z : Int, b n = 4 * z + 2 := by
  have pair : ∀ n : Nat,
      (∃ z : Int, b n = 4 * z + 2) ∧ (∃ z : Int, b (n + 1) = 4 * z + 2) := by
    intro n
    induction n with
    | zero =>
      exact ⟨⟨0, by change b 0 = 2; exact h0⟩, ⟨17, by change b 1 = 70; exact h1⟩⟩
    | succ n ih =>
      obtain ⟨⟨z, hz⟩, ⟨w, hw⟩⟩ := ih
      refine ⟨⟨w, hw⟩, ⟨34 * w - z + 16, ?_⟩⟩
      change b (n + 2) = _
      rw [hrec n, hw, hz]
      omega
  exact fun n => (pair n).1

/-- The even-time centered difference acts by off-diagonal integer multiples. -/
theorem even_centered_difference (a b x y : Int) :
    ((a * x + 2 * b * y) - (a * x - 2 * b * y),
      (b * x + a * y) - (-b * x + a * y)) =
    (4 * b * y, 2 * b * x) := by
  apply Prod.ext <;> dsimp <;> grind

/-- At odd time the centered difference is a scalar times a fixed integer matrix. -/
theorem odd_centered_difference (a b x y : Int) :
    (((3 * a + 4 * b) * x + (4 * a + 6 * b) * y) - (a * x - 2 * b * y),
      ((2 * a + 3 * b) * x + (3 * a + 4 * b) * y) - (-b * x + a * y)) =
    (2 * (a + 2 * b) * (x + 2 * y), 2 * (a + 2 * b) * (x + y)) := by
  apply Prod.ext <;> dsimp <;> grind

end Bgs.PellAntipodalSourceArithmetic
