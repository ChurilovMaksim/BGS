import Lean

namespace Bgs.AnchoredContact

/-- Curvature budget in hundredths. A distinct active endpoint occurs
at least once in the interior, contributing two additional incidences. -/
theorem anchored_margin (inside free : Int) (hi : 1 ≤ inside) (hf : free ≤ 102) :
    42 ≤ 48 * (1 + 2 * inside) - free := by omega

/-- Along a tied diagonal the two endpoints each contribute one incidence. -/
theorem tied_margin (inside free : Int) (hi : 1 ≤ inside) (hf : free ≤ 152) :
    40 ≤ 48 * (2 + 2 * inside) - free := by omega

/-- A nonzero diagonal with opposite phase sign is not covered by the
previous comparison when the interior incidence is absent. -/
theorem pair_only_budget : (48 : Int) * 2 - 152 < 0 := by decide

/-- The two-dimensional mesh gain accounts for two endpoint variables.
All exponents are doubled. -/
theorem distinct_endpoint_budget (rank : Int) :
    -2 + 4 - (rank + 1) - 1 - 2 = -(rank + 2) := by omega

/-- Four allowed image labels; the free stationary congruence fixes the next. -/
theorem zero_image_successor (a b : Nat) (ha : a < 4) (hb : b < 4)
    (h : 3 * b % 4 = a) : b = (4 - a) % 4 := by omega

/-- Denominator-cleared two-step Jacobi system for five edges. -/
theorem mirror_jacobi (g : Int) :
    g * (g - 1) - 1 = g * g - g - 1 ∧ g * 1 - (g - 1) = 1 := by
  constructor <;> grind

/-- The two-by-two antisymmetric Hessian times its adjugate. -/
theorem mirror_adjugate (g u v : Int) :
    g * ((g + 1) * u + v) - (u + g * v) = (g * g + g - 1) * u ∧
    (g + 1) * (u + g * v) - ((g + 1) * u + v) = (g * g + g - 1) * v := by
  constructor <;> grind

/-- Positivity of the numerator and denominator of the five-step
coefficient with the square of the nonzero mixed jet removed. -/
theorem quartic_positive (g : Nat) (h : 6 ≤ g) :
    0 < (g - 2)^4 * ((g + 1) * (g^2 - 1)^2 + 2 * (g^2 - 1) + g) ∧
    0 < (g^2 - g - 1)^4 * (g^2 + g - 1) := by
  have hh : 6 * g ≤ g^2 := by
    rw [Nat.pow_two]
    exact Nat.mul_le_mul_right g h
  constructor
  · exact Nat.mul_pos (Nat.pow_pos (by omega)) (by omega)
  · exact Nat.mul_pos (Nat.pow_pos (by omega)) (by omega)

/-- Clearing the positive denominators in (9/8)(7/25)/(1-7/25) = 7/16. -/
theorem alternating_tail : 9 * 7 * 16 = 7 * 8 * (25 - 7) ∧ 7 < 16 := by decide

end Bgs.AnchoredContact
