import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

set_option autoImplicit false

namespace Bgs.EvenPellNormCongruence

/-- The two-coordinate norm rewrite underlying the improved 2-adic modulus.
The old coordinates are both multiples of g; a perturbation by d in both
coordinates changes the norm by a multiple of d*g if g divides d. -/
theorem quadraticNormDifference
    (a b x y g e : ℤ) :
    (g*a + g*e*x)^2 - 2*(g*b + g*e*y)^2 - ((g*a)^2 - 2*(g*b)^2)
      = (g*e)*g*(2*a*x - 4*b*y + e*x^2 - 2*e*y^2) := by
  ring

theorem norm_sub_dvd
    (a b c d m g : ℤ) (hg : g ∣ m)
    (ha : g ∣ a) (hb : g ∣ b)
    (hc : m ∣ c - a) (hd : m ∣ d - b) :
    m * g ∣ c^2 - 2*d^2 - (a^2 - 2*b^2) := by
  obtain ⟨e, rfl⟩ := hg
  obtain ⟨A, rfl⟩ := ha
  obtain ⟨B, rfl⟩ := hb
  obtain ⟨X, hX⟩ := hc
  obtain ⟨Y, hY⟩ := hd
  have hc' : c = g*A + g*e*X := by omega
  have hd' : d = g*B + g*e*Y := by omega
  rw [hc', hd', quadraticNormDifference]
  exact dvd_mul_right _ _

end Bgs.EvenPellNormCongruence

#print axioms Bgs.EvenPellNormCongruence.norm_sub_dvd
