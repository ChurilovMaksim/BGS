import Lean

/-!
# Negative Pell: finite two-centre torus arithmetic

This file formalizes integer identities used to recut the two centres, and the
integer numerator change of the bare chirp. It does not formalize CRT counting,
the Weyl phase convention, the nonlinear two-pulse approximation, or any
spectral or oscillatory estimate.
-/

namespace Bgs.NegativePellTorusGrid

theorem coordinate_inverse (N v k l : Int)
    (hp : N * N - 2 * v * v = -1) :
    let i := 2 * v * k - N * l
    let j := -N * k + v * l
    v * i + N * j = k ∧ N * i + 2 * v * j = l := by
  dsimp
  constructor
  · grind
  · grind

theorem two_centre_coordinates (N v k l : Int)
    (hp : N * N - 2 * v * v = -1) :
    let a := 4 * v * v - 1
    let b := 2 * N * v
    let i := 2 * v * k - N * l
    let j := -N * k + v * l
    k + (a * k - b * l) = 2 * v * i ∧
    l + (-2 * b * k + a * l) = 4 * v * j ∧
    k - (a * k - b * l) = 2 * N * j ∧
    l - (-2 * b * k + a * l) = 2 * N * i := by
  dsimp
  refine ⟨?_, ?_, ?_, ?_⟩
  · grind
  · grind
  · grind
  · grind

def chirpNumerator (a v k l : Int) : Int :=
  a * (2 * k ^ 2 - l ^ 2) + 8 * v * k * l

theorem chirp_numerator_shift (a v k l e₁ e₂ : Int) :
    chirpNumerator a v (k + 2 * v * e₁) (l + 4 * v * e₂) -
      chirpNumerator a v k l =
      8 * v * (a * (e₁ * k - e₂ * l + v * e₁ ^ 2 - 2 * v * e₂ ^ 2) +
        4 * v * e₂ * k + 2 * v * e₁ * l + 8 * v ^ 2 * e₁ * e₂) := by
  unfold chirpNumerator
  grind


/-- The bare chirp ratio is the exact two-coordinate checkerboard modulo its denominator. -/
theorem chirp_checkerboard (A V k l e₁ e₂ : Int) :
    let a := 2 * A + 1
    let v := 2 * V + 1
    ∃ t : Int,
      chirpNumerator a v (k + 2 * v * e₁) (l + 4 * v * e₂) -
        chirpNumerator a v k l - 8 * v * (e₁ * k + e₂ * l + e₁) =
        16 * v * t := by
  dsimp
  let q := e₁ / 2
  let b := e₁ % 2
  have he : e₁ = 2 * q + b := by
    dsimp [q, b]
    omega
  have hb : b = 0 ∨ b = 1 := by
    dsimp [b]
    omega
  have hb2 : b * b = b := by
    rcases hb with h | h <;> simp [h]
  refine ⟨A * e₁ * k - (A + 1) * e₂ * l +
    ((2 * A + 1) * V + A) * e₁ ^ 2 + 2 * q ^ 2 + (2 * b - 1) * q -
    (2 * A + 1) * (2 * V + 1) * e₂ ^ 2 + 2 * (2 * V + 1) * e₂ * k +
    (2 * V + 1) * e₁ * l + 4 * (2 * V + 1) ^ 2 * e₁ * e₂, ?_⟩
  rw [chirp_numerator_shift]
  grind

end Bgs.NegativePellTorusGrid
