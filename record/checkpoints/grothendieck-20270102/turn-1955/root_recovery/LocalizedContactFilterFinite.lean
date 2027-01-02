import Mathlib

/- Bounded algebraic scope: exact two-direction Laurent contact identity,
   including one finite geometric-polynomial factor. Not the analytic theorem. -/
namespace LocalizedContactFilterFinite

theorem exact_contact_base (z₁ z₂ w₁ w₂ : ℚ)
    (h₁ : z₁ * w₁ = 1) (h₂ : z₂ * w₂ = 1) :
    let c := (1 / 2 : ℚ) + (z₁ + w₁ + z₂ + w₂) / 8
    1 - c = ((z₁ - 1) * (w₁ - 1) + (z₂ - 1) * (w₂ - 1)) / 8 := by
  dsimp
  linear_combination -(1/8 : ℚ) * h₁ - (1/8 : ℚ) * h₂

theorem geometric_factor (c : ℚ) (L : ℕ) :
    (1 - c) * (∑ r ∈ Finset.range L, c ^ r) = 1 - c ^ L := by
  induction L with
  | zero => simp
  | succ L ih =>
    rw [Finset.sum_range_succ, mul_add, ih, pow_succ]
    ring

theorem exact_contact_power (z₁ z₂ w₁ w₂ : ℚ) (L : ℕ)
    (h₁ : z₁ * w₁ = 1) (h₂ : z₂ * w₂ = 1) :
    let c := (1 / 2 : ℚ) + (z₁ + w₁ + z₂ + w₂) / 8
    1 - c ^ L =
      (z₁ - 1) * ((w₁ - 1) / 8 * (∑ r ∈ Finset.range L, c ^ r)) +
      (z₂ - 1) * ((w₂ - 1) / 8 * (∑ r ∈ Finset.range L, c ^ r)) := by
  dsimp
  rw [← geometric_factor]
  rw [exact_contact_base z₁ z₂ w₁ w₂ h₁ h₂]
  ring

end LocalizedContactFilterFinite
