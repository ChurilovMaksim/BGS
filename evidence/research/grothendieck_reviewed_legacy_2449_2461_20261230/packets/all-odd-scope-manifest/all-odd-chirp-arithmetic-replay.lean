import Mathlib.Tactic.Ring
import Mathlib.Algebra.Group.Even

/-!
# Arithmetic behind the same cat in both parities

This file verifies the integer chirp period, the phase difference for a shift,
and the signed three-shear composition. It does not formalize the Fourier
matrix, the real exponential, or any even-dimensional spectral limit.
-/

namespace Bgs.AllDimensionsChirpArith

def chirp (n j : ℤ) : ℤ := j ^ 2 + n * j

theorem chirp_period (n j : ℤ) :
    chirp n (j + n) - chirp n j = (2 * n) * (j + n) := by
  unfold chirp
  ring

theorem chirp_shift (n j a : ℤ) :
    chirp n (j + a) - chirp n j = 2 * j * a + a ^ 2 + n * a := by
  unfold chirp
  ring

def upper (z : ℤ × ℤ) : ℤ × ℤ := (z.1 + z.2, z.2)
def lowerTwo (z : ℤ × ℤ) : ℤ × ℤ := (z.1, 2 * z.1 + z.2)

theorem three_shears (a b : ℤ) :
    upper (lowerTwo (upper (a, b))) = (3 * a + 4 * b, 2 * a + 3 * b) := by
  apply Prod.ext <;> simp only [upper, lowerTwo] <;> ring

theorem two_sign_exponents_even (a b : ℤ) :
    Even (b + (lowerTwo (upper (a, b))).2) := by
  refine ⟨a + 2 * b, ?_⟩
  simp only [upper, lowerTwo]
  ring

end Bgs.AllDimensionsChirpArith
#print axioms Bgs.AllDimensionsChirpArith.chirp_period
#print axioms Bgs.AllDimensionsChirpArith.chirp_shift
#print axioms Bgs.AllDimensionsChirpArith.three_shears
#print axioms Bgs.AllDimensionsChirpArith.two_sign_exponents_even
