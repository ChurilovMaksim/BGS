import Std
/-! Finite coordinate, local quadratic and counting budgets only.
Not a formalization of native stable gap or actual complex Gaussian limit. -/
namespace Bgs.UniformGaugeCocyclePhaseConditioningFinite

/-- Second-order scalar bridge recurrence is the exact elimination of x. -/
theorem markRecurrence (y nextX nextY nextNextY mark : Int)
    (h1 : nextX = -y+mark) (h2 : nextNextY=nextX+6*nextY) :
    mark=nextNextY-6*nextY+y := by omega

/-- Anchor coordinate pair determines both gauge coordinates. -/
theorem anchorPair (x y nextY : Int) (h : nextY=x+6*y) :
    x=nextY-6*y := by omega

/-- The cocycle local term expands into its two adjacent products
and the quadratic on-site term (before modular-half reduction). -/
theorem localCocycle (u prev x next : Int) :
    u*x*(next-6*x+prev)=u*(x*next+x*prev-6*x*x) := by grind

/-- Odd proper scalar index is at least three, giving the uniform Gauss cap. -/
theorem oddProperIndex (N g k : Nat) (hn : N%2=1) (h : N=g*k) (hk : 2≤k) :
    3*g≤N := by
  by_cases h3 : 3≤k
  · calc 3*g = g*3 := Nat.mul_comm _ _
         _ ≤ g*k := Nat.mul_le_mul_left g h3
         _ = N := h.symm
  · have hk2 : k=2 := by omega
    subst k
    omega

/-- Removed anchor pairs can remove no more than their two indices' worth
of the disjoint candidate adjacent pairs. -/
theorem pairRemoval (candidate surviving removed inner : Nat)
    (h : candidate=surviving+removed) (hr : removed≤2*inner) :
    candidate≤surviving+2*inner := by omega

/-- Finite Fourier probability budget with the correct nonzero-fiber denominator. -/
theorem phaseFiberBudget (N size probabilityNum error : Nat)
    (h : N*probabilityNum≥size*error) : size*error≤N*probabilityNum := h

end Bgs.UniformGaugeCocyclePhaseConditioningFinite
#print axioms Bgs.UniformGaugeCocyclePhaseConditioningFinite.markRecurrence
#print axioms Bgs.UniformGaugeCocyclePhaseConditioningFinite.anchorPair
#print axioms Bgs.UniformGaugeCocyclePhaseConditioningFinite.localCocycle
#print axioms Bgs.UniformGaugeCocyclePhaseConditioningFinite.oddProperIndex
#print axioms Bgs.UniformGaugeCocyclePhaseConditioningFinite.pairRemoval
#print axioms Bgs.UniformGaugeCocyclePhaseConditioningFinite.phaseFiberBudget
