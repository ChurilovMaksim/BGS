import Lean
/-! Finite algebra at the two Ward identities, Brascamp--Lieb variance closure,
and screened/subtracted pair energies. No real integral theorem is a hypothesis
of the implementation; no claim to formalize the analytic asymptotics. -/
namespace Bgs.AllBetaFusedScreeningFinite

/-- The two genuine integrated identities uniquely give the cleared mean of
the inverse squared sine susceptibility; valid formally even if m=0. -/
theorem eliminateWard (l k m h t : Rat)
    (global : 2*l*k*t=m+h)
    (radial : (2*l*k+l-1)*h=m+l*m*(m-1)+l*t) :
    (2*k+1)*(2*l*k-1)*(m+h)=2*l*k*m*(m+2*k) := by
  have hw := congrArg (fun z : Rat => 2*k*z) radial
  grind

/-- The algebraic closure step in the susceptibility variance estimate. -/
theorem blClosure (l k w s : Rat) (h : l*k*w ≤ 2*(w+s)) :
    (l*k-2)*w ≤ 2*s := by grind

/-- The pair field collapses to a constant plus the product of cotangents. -/
theorem pairCot (a b c : Rat) (h : (b-a)*c=1+a*b) :
    (a-b)*c = -(1+a*b) := by grind

/-- Saturation and the bulk correction come from two separate quadratic terms. -/
theorem screeningInterpolation (z : Rat) :
    3*(1-z)+2*z = 3-z := by grind

def s1 : List Rat → Rat | [] => 0 | q::xs => q+s1 xs
def s2 : List Rat → Rat | [] => 0 | q::xs => q*q+s2 xs
def nu : List Rat → Rat | [] => 0 | _::xs => 1+nu xs
def row (x : Rat) : List Rat → Rat
 | [] => 0
 | y::ys => (x-y)*(x-y)+row x ys
def pairSq : List Rat → Rat
 | [] => 0
 | y::ys => row y ys+pairSq ys

theorem rowExpand (x : Rat) (xs : List Rat) :
    row x xs=nu xs*x*x-2*x*s1 xs+s2 xs := by
  induction xs with
  | nil => simp [row,nu,s1,s2] <;> grind
  | cons y ys ih => simp only [row,nu,s1,s2,ih]; grind

/-- Actual sum over unordered pairs, not a division-by-k formula at k=0. -/
theorem allPairVariance (xs : List Rat) :
    pairSq xs=nu xs*s2 xs-s1 xs*s1 xs := by
  induction xs with
  | nil => simp [pairSq,nu,s2,s1] <;> grind
  | cons x ys ih => simp only [pairSq,rowExpand,nu,s2,s1,ih]; grind

end Bgs.AllBetaFusedScreeningFinite

#print axioms Bgs.AllBetaFusedScreeningFinite.eliminateWard
#print axioms Bgs.AllBetaFusedScreeningFinite.blClosure
#print axioms Bgs.AllBetaFusedScreeningFinite.pairCot
#print axioms Bgs.AllBetaFusedScreeningFinite.screeningInterpolation
#print axioms Bgs.AllBetaFusedScreeningFinite.rowExpand
#print axioms Bgs.AllBetaFusedScreeningFinite.allPairVariance
