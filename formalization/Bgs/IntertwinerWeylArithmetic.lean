import Mathlib.Tactic.Ring
import Mathlib.Algebra.Group.Even

/-!
# Integer arithmetic of the Weyl sector construction

The sign correction and determinant identity are verified separately from
the Hilbert-space, representation, and spectral-transfer arguments.
-/

namespace Bgs.IntertwinerWeylArithmetic

theorem determinant_scale (a b c d x y z w : ℤ) :
    (a * x + b * y) * (c * z + d * w) -
      (c * x + d * y) * (a * z + b * w) =
    (a * d - b * c) * (x * w - y * z) := by
  ring

private theorem square_sub_even (x : ℤ) : Even (x ^ 2 - x) := by
  have h : x % 2 = 0 ∨ x % 2 = 1 := by omega
  rcases h with h | h
  · have hx : x = (x / 2) * 2 := by omega
    refine ⟨(x / 2) * (2 * (x / 2) - 1), ?_⟩
    conv_lhs => rw [hx]
    ring
  · have hx : x = (x / 2) * 2 + 1 := by omega
    refine ⟨(x / 2) * (2 * (x / 2) + 1), ?_⟩
    conv_lhs => rw [hx]
    ring

theorem correction_is_linear (a b c d x y : ℤ)
    (hdet : Odd (a * d - b * c)) :
    Even ((a * x + b * y) * (c * x + d * y) - x * y -
      (a * c * x + b * d * y)) := by
  obtain ⟨h, hh⟩ := hdet
  obtain ⟨u, hu⟩ := square_sub_even x
  obtain ⟨v, hv⟩ := square_sub_even y
  refine ⟨a * c * u + b * d * v + (h + b * c) * x * y, ?_⟩
  calc
    _ = a * c * (x ^ 2 - x) + b * d * (y ^ 2 - y) +
      (a * d - b * c - 1 + 2 * b * c) * x * y := by ring
    _ = _ := by rw [hh, hu, hv]; ring

theorem even_shift_character (n a b x y : ℤ) (hn : Even n) :
    Even ((a * y + b * x + n * x * y) - (a * y - b * x)) := by
  obtain ⟨h, hh⟩ := hn
  refine ⟨b * x + h * x * y, ?_⟩
  rw [hh]
  ring

theorem midpoint_quadratic_cocycle (a b x y : ℤ) :
    Even ((a + x) * (b + y) - a * b - x * y - (a * y - b * x)) := by
  refine ⟨b * x, ?_⟩
  ring

theorem odd_linear_shift (n u : ℤ) (hn : Odd n) : Even (n * u - u) := by
  obtain ⟨h, hh⟩ := hn
  refine ⟨h * u, ?_⟩
  rw [hh]
  ring

end Bgs.IntertwinerWeylArithmetic

#print axioms Bgs.IntertwinerWeylArithmetic.determinant_scale
#print axioms Bgs.IntertwinerWeylArithmetic.correction_is_linear

#print axioms Bgs.IntertwinerWeylArithmetic.even_shift_character

#print axioms Bgs.IntertwinerWeylArithmetic.midpoint_quadratic_cocycle
#print axioms Bgs.IntertwinerWeylArithmetic.odd_linear_shift
