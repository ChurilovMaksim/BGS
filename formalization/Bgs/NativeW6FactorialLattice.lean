import Std
import Std.Tactic

/-! Exact finite cores for the physical W6 factorial count lattice theorem.
Rational Poisson-numerator algebra/positivity and cube-tail balance, and
integer reciprocal phase on every finite rational turn grid. These are not
a formalization of the W6 estimates, the analytic limits, or Sine₂. -/
namespace Bgs.NativeW6FactorialLattice

/-- After clearing the positive Poisson denominators; c represents cosh s,
h represents sinh s and x represents cos theta. -/
theorem twoRadiusNumerator (h c x : Rat) :
    2*h*(2*c^2-1-x) - 2*h*c*(c-x) = 2*h*(c-1)*(c+1+x) := by
  grind

theorem twoRadiusNonnegative (h c x : Rat) (hh : 0 ≤ h) (hc : 1 ≤ c)
    (hx : -1 ≤ x) : 0 ≤ 2*h*(2*c^2-1-x) - 2*h*c*(c-x) := by
  rw [twoRadiusNumerator]
  have h₁ : 0 ≤ c-1 := by grind
  have h₂ : 0 ≤ c+1+x := by grind
  exact Rat.mul_nonneg (Rat.mul_nonneg (Rat.mul_nonneg (by decide) hh) h₁) h₂

/-- Balance of integrated cubic tail at scale a*b for frequency b^3;
the polynomial form clears the denominator (a*b)^2. -/
theorem saturatedCubicTailCleared (a b : Rat) :
    b^3*a^3 = (a*b)*(a*b)^2 := by grind

/-- Integer reciprocal character on ANY rational turn grid with scale d:
k*(n-L) has the same residue as -k*L, with L=l/d. -/
theorem integerCountGridPhase (k n l d : Int) :
    (k*(n*d-l)) % d = (-k*l) % d := by
  have h : k*(n*d-l) = (-k*l)+(k*n)*d := by grind
  rw [h, Int.add_mul_emod_self_right]

/-- Regulator-dependent diagonal prefactor in the three-logarithm kernel. -/
theorem thinSlitConstant : (3:Nat)^4 * 64 = 81 * (2^4*4) := by decide

#print axioms twoRadiusNumerator
#print axioms twoRadiusNonnegative
#print axioms saturatedCubicTailCleared
#print axioms integerCountGridPhase
#print axioms thinSlitConstant

end Bgs.NativeW6FactorialLattice
