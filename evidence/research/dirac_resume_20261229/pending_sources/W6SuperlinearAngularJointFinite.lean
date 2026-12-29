import Lean

/-! Finite algebraic kernels for the subprincipal graph extraction and full ordinary-half aliases.
The analytic variable-disk contraction, packet estimates and asymptotic joint laws are not formalized. -/
namespace Bgs.W6SuperlinearAngularJointFinite

structure V3 where
  a : Rat
  b : Rat
  c : Rat

def dot (u v : V3) := u.a*v.a+u.b*v.b+u.c*v.c

/-- Order-zero kernel row / graph derivative have opposite parity, as do
order-one row and zero graph. The scalar derivative is identically zero. -/
theorem parityScalar (w₀ w₁ v₀ v₁ : V3)
    (h₁ : w₀.b=0) (h₂ : w₁.a=0) (h₃ : w₁.c=0)
    (h₄ : v₀.b=0) (h₅ : v₁.a=0) (h₆ : v₁.c=0) :
    dot w₁ v₀ + dot w₀ v₁=0 := by
  simp [dot,h₁,h₂,h₃,h₄,h₅,h₆]; grind

/-- Subtracting the finite zero-parameter graph is necessary in the divided difference. -/
theorem subtractFiniteGraph (s a b v w : Rat) (hs : s≠0) :
    ((((a+s*s*v)-(b+s*s*w))-(a-b))/(s*s))=v-w := by
  have hn : s*s≠0 := by grind
  grind

/-- Full unreduced ordinary-half Weyl phase of two translations at basis letter j.
Dropping the alias phase need not preserve this integer identity. -/
theorem exactWeylPhase (a b c d j : Int) :
 d*(2*j+c)+b*(2*(j+c)+a)
   = (b+d)*(2*j+a+c)+(b*c-a*d) := by grind

/-- Adding an actual auxiliary dimension K to a position label changes half-phase by K b. -/
theorem auxiliaryAlias (a b j K : Int) :
 b*(2*j+(a+K))=b*(2*j+a)+K*b := by grind

/-- True charge times original h is the magnitude entering the extracted one-step mark. -/
theorem subprincipalScale (k h m actual appr : Rat) :
    k*(m*(h*actual)) - (k*h)*(m*appr) = (k*h)*m*(actual-appr) := by grind

/-- Integrating angular leakage of a radial measure never requires dividing by its small mass. -/
theorem leakageBound (w length err budget : Rat) (hw : 0≤w)
    (hl : length≤err+budget) : w*length≤w*err+w*budget := by
  have hp := Rat.mul_le_mul_of_nonneg_left hl hw
  grind

/-- A fixed real-part margin survives any individually controlled positive costs. -/
theorem totalSlack (margin a b c r : Rat) (h₁ : a+b+c≤r) (h₂ : r<margin) :
    0<margin-(a+b+c) := by grind

end Bgs.W6SuperlinearAngularJointFinite
