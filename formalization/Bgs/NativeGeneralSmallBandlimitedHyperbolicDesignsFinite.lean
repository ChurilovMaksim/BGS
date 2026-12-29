/- Exact arithmetic of the general theta subgroup and arbitrary prescribed
near-critical exponent. No Lean formalization of the infinite operator proof. -/
import Std
namespace Bgs.GeneralSmallBandlimitedHyperbolicDesigns

theorem thetaProductParity (a b c d x y : Int) :
    ∃ z : Int, ((2*a+1)*x+2*b*y)*(2*c*x+(2*d+1)*y)-x*y=2*z := by
  refine ⟨x*(c*x+d*y)+y*(a*x+b*y)+2*(a*x+b*y)*(c*x+d*y), ?_⟩
  grind

theorem determinantCovariance (a b c d x y u v : Int) :
    (a*x+b*y)*(c*u+d*v)-(c*x+d*y)*(a*u+b*v)=(a*d-b*c)*(x*v-y*u) := by
  grind

/-- J B = B^{-T} J in integer coordinates when det B=1:
the right matrix is already the adjugate-transposed action. -/
theorem dualSymplectic (a b c d x y : Int) :
    (c*x+d*y,-(a*x+b*y))=(d*y-(-c)*x,-b*y- a*x) := by apply Prod.ext <;> grind

/-- Clear the positive denominator of the central contraction rate margin
for arbitrary rational K=p/q>1. -/
theorem arbitraryKmarginIdentity (p q : Int) :
  (7*p+q)*(3*p+q)-16*p*(p+q)=(p-q)*(5*p-q) := by grind

theorem arbitraryKmargin (p q : Nat) (h : q<p) :
    0<(p-q)*(5*p-q) := by
  exact Nat.mul_pos (by omega) (by omega)

end Bgs.GeneralSmallBandlimitedHyperbolicDesigns
