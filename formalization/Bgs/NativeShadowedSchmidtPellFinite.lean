import Std

/-! Narrow finite Pell arithmetic for assigned periodic character spacing.
No formalization of torus dynamics, hyperbolic stability, irrationality,
operator compression, or actual Holonomy. -/
namespace NativeShadowedSchmidtPellFinite

def pell (x y : Int) : Int := x*x-2*y*y

theorem pell_step (x y : Int) :
    pell (3*x-4*y) (-2*x+3*y) = pell x y := by
  unfold pell
  grind

-- The commutant form of L^p-I multiplies the Pell form by its determinant.
theorem pell_factor (a b x y : Int) :
    pell (a*x-2*b*y) (-b*x+a*y) = (a*a-2*b*b)*pell x y := by
  unfold pell
  grind

-- Integer products of these factors retain the same commutant form.
theorem composed_x (a b c d x y : Int) :
    a*(c*x-2*d*y)-2*b*(-d*x+c*y)
      = (a*c+2*b*d)*x-2*(a*d+b*c)*y := by grind

theorem composed_y (a b c d x y : Int) :
    -b*(c*x-2*d*y)+a*(-d*x+c*y)
      = -(a*d+b*c)*x+(a*c+2*b*d)*y := by grind

theorem assigned_cycle_budget (p q d K : Nat) (h : p+q ≤ d) (hd : d≤K) :
    p+q ≤ K := by omega

theorem nonzero_norm (x : Int) (h : x ≠ 0) :
    1 ≤ x.natAbs := by omega

theorem noalias_integer (n : Int) (h₁ : -1 < n) (h₂ : n < 1) : n=0 := by omega

theorem inverse_power_margin (k x : Nat) (h : 2*k ≤ x) :
    k ≤ x-k := by omega

end NativeShadowedSchmidtPellFinite

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms NativeShadowedSchmidtPellFinite.pell_step
#print axioms NativeShadowedSchmidtPellFinite.pell_factor
#print axioms NativeShadowedSchmidtPellFinite.composed_x
#print axioms NativeShadowedSchmidtPellFinite.composed_y
#print axioms NativeShadowedSchmidtPellFinite.assigned_cycle_budget
#print axioms NativeShadowedSchmidtPellFinite.nonzero_norm
#print axioms NativeShadowedSchmidtPellFinite.noalias_integer
#print axioms NativeShadowedSchmidtPellFinite.inverse_power_margin
