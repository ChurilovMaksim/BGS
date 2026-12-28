/- Exact arithmetic of the four irreducible sector dimensions and partial
swap obstruction in the nonnative scope countermodel. -/
import Std
namespace Bgs.FourLegHighRankCountermodels

/-- Dimensions cleared by four. -/
theorem fourSectorDimensionSum (a b : Int) :
  a*(a+1)*b*(b+1)+a*(a+1)*b*(b-1)+a*(a-1)*b*(b+1)+a*(a-1)*b*(b-1)=4*(a*b)^2 := by
  grind

/-- Both ++ and -- have global sign +. A global scalar+symmetric swap
linear combination cannot take opposite partial-swap signs on them. -/
theorem partialNotGlobal (c d : Int) (hpp : c+d=1) (hmm : c+d= -1) : False := by omega

theorem overlapBound (a b c d x y z w : Nat) :
    a*x+b*y+c*z+d*w≤(a+b+c+d)*(x+y+z+w) := by
  grind

/-- Finite inequality underlying the square-rank sector lower bound. -/
theorem factorHalf (a : Nat) (h : 2≤a) : a≤2*(a-1) := by omega

theorem minSectorScale (a b : Nat) (ha : 2≤a) (hb : 2≤b) :
    a*b≤(2*(a-1))*(2*(b-1)) :=
  Nat.mul_le_mul (factorHalf a ha) (factorHalf b hb)

end Bgs.FourLegHighRankCountermodels
