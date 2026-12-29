import Lean

/-! Exact signed-count, transport-scale, endpoint-power and new corridor algebra;
not a formalization of limiting factorial statistics or infinite arithmetic. -/
namespace Bgs.NativeCayleyFluxExtraFactorialOrderFinite

theorem crossingDirection (a c j : Int) :
  ¬((a<j ∧ j≤c) ∧ (c<j ∧ j≤a)) := by omega

theorem indexShift (a c b : Int) : (c-b)-a=(c-a)-b := by omega

theorem positiveCrossing (m : Nat) (hm : 1≤m) : m+8 ≤ 9*m := by omega

theorem trackPacking (j : Nat) : 2*j ≤ 2*(j+1) := by omega

theorem cubicPacking (q : Rat) : (q+1)^3-q^3=3*q^2+3*q+1 := by grind

theorem sixthRankToSeventh :
  (6:Nat)+1=7 ∧ 3*(8-1)+16=3*8+13 ∧ 9*(8-1)+14=9*8+5 := by decide

theorem cutoffChange (k : Rat) :
  (3*(k-1)+16=3*k+13) ∧ (9*(k-1)+14=9*k+5) := by grind

theorem strictExponentImprovement (k : Rat) :
  (3*k+13)*(9*k+14)-(3*k+16)*(9*k+5)=102 := by grind

theorem signedPrimitiveAtTwoCuts (low high m z : Int)
   (h₁ : low-m≤z) (h₂ : z≤high+m) :
  -(low.natAbs+high.natAbs : Int)-m≤z ∧ z≤(low.natAbs+high.natAbs : Int)+m := by omega

end Bgs.NativeCayleyFluxExtraFactorialOrderFinite
