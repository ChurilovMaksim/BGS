import Lean
/-! Exact finite ingredients; does not formalize probability or prove an unshifted limit. -/
namespace Bgs.NativeCenteredLateLawFinite

def squareSum : List Rat → Rat
 | [] => 0
 | x::xs => x*x + squareSum xs

theorem finiteInfluence (d : Rat) (l : List Rat)
    (h : ∀ x ∈ l, 0 ≤ x ∧ x ≤ d) : squareSum l ≤ d*l.sum := by
  induction l with
  | nil => simp [squareSum]
  | cons a xs ih =>
    have ha := h a (by simp)
    have hh : ∀ x ∈ xs, 0 ≤ x ∧ x ≤ d := by
      intro x hx; exact h x (by simp [hx])
    have h2 := ih hh
    have h3 : a*a ≤ a*d := Rat.mul_le_mul_of_nonneg_left ha.2 ha.1
    simp [squareSum]; grind

theorem twoEigenTail (s a b : Rat) :
   (1+s*a)*(1+s*b)=1+s*(a+b)+s^2*a*b := by grind

theorem densityCutoff (u : Rat) (h : u ≠ 0) : (u/2)^4 /u=u^3/16 := by grind

theorem commonProfile (a b m d : Rat) : a*m*d + b*m*d = (a+b)*m*d := by grind

theorem covarianceTrace (a b : Rat) :
    a^2+b^2+(a+b)^2=2*(a^2+a*b+b^2) := by grind

theorem traceTailWeight (a b : Rat) (h1 : 0 ≤ a) (h2 : a ≤ b) :
    a*a ≤ a*b := Rat.mul_le_mul_of_nonneg_left h2 h1

theorem finiteDust (a b c : Rat) (h : a+b+c=1) :
    c = 1-a-b := by grind

#print axioms finiteInfluence
#print axioms twoEigenTail
#print axioms densityCutoff
#print axioms commonProfile
#print axioms covarianceTrace
#print axioms traceTailWeight
#print axioms finiteDust
end Bgs.NativeCenteredLateLawFinite
