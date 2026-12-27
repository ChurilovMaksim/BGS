import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic

/-! Exact algebraic cores for the physical W6 factorial count lattice theorem:
two-radius kernel factorization, cubic tail saturation, and reciprocal-lattice
phase of an integer count. The W6 estimates/analytic limits are NOT formalized. -/
namespace Bgs.NativeW6FactorialLattice

/-- After clearing the positive Poisson denominators; c = cosh s, h = sinh s,
x = cos theta. The factor c-1 produces the two extra orders of tail. -/
theorem twoRadiusNumerator (h c x : ℝ) :
    2*h*(2*c^2-1-x) - 2*h*c*(c-x) = 2*h*(c-1)*(c+1+x) := by
  ring

theorem twoRadiusNonnegative (h c x : ℝ) (hh : 0 ≤ h) (hc : 1 ≤ c)
    (hx : -1 ≤ x) : 0 ≤ 2*h*(2*c^2-1-x) - 2*h*c*(c-x) := by
  rw [twoRadiusNumerator]
  have h₁ : 0 ≤ c-1 := by linarith
  have h₂ : 0 ≤ c+1+x := by linarith
  positivity

/-- At the splitting distance a*b for frequency b^3, integrated cubic
tail b^3*a^3/(a*b)^2 is exactly a*b (before the universal constants). -/
theorem saturatedCubicTail (a b : ℝ) (ha : a ≠ 0) (hb : b ≠ 0) :
    b^3*a^3/(a*b)^2 = a*b := by
  field_simp [ha, hb] <;> ring

/-- Reciprocal-lattice characters of the sharp count have no fluctuating
part. An arbitrary complex offset is allowed (the application uses real L). -/
theorem integerCountPhase (k n : ℤ) (L : ℂ) :
    Complex.exp ((k : ℂ) * (2 * Real.pi * Complex.I) * ((n : ℂ) - L))
      = Complex.exp (-(k : ℂ) * (2 * Real.pi * Complex.I) * L) := by
  have split : (k : ℂ) * (2 * Real.pi * Complex.I) * ((n : ℂ) - L)
      = -(k : ℂ) * (2 * Real.pi * Complex.I) * L
        + ((k*n : ℤ) : ℂ) * (2 * Real.pi * Complex.I) := by
    push_cast
    ring
  rw [split, Complex.exp_add, Complex.exp_int_mul_two_pi_mul_I, mul_one]

#print axioms twoRadiusNumerator
#print axioms twoRadiusNonnegative
#print axioms saturatedCubicTail
#print axioms integerCountPhase

end Bgs.NativeW6FactorialLattice
