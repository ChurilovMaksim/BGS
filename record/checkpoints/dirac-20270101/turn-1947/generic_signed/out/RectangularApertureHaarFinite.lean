import Std
import Std.Tactic

/-! Finite algebra of the rectangular first-arrival product and finite
Haar rank-one contact certificate. The analytic cone, character
orthogonality and asymptotic statements are proved in writing. -/
namespace Bgs.RectangularApertureHaar

theorem productEdge (a b c d : Rat) : (a*b)*(c*d) = (a*c)*(b*d) := by grind

theorem twoStepTensor (a b c d e f g h : Rat) :
  (a*b)*(c*d)+(a*b)*(e*f)+(g*h)*(c*d)+(g*h)*(e*f)=
  (a*b+g*h)*(c*d+e*f) := by grind

theorem rankComplement (n r : Int) : n^2-(n-r)^2=2*n*r-r^2 := by grind

def rankRatio (k m : Rat) : Nat → Rat
  | 0 => 1
  | r+1 => rankRatio k m r * ((k + (r+1 : Nat))/(k+m+(r+1 : Nat)))

theorem rankOneRatio (k m : Rat) : rankRatio k m 1 = (k+1)/(k+m+1) := by simp [rankRatio]

theorem rankTwoRatio (k m : Rat) : rankRatio k m 2 = ((k+1)/(k+m+1))*((k+2)/(k+m+2)) := by simp [rankRatio]

/-- Finite one-rank summand identifies the harmonic contact term. -/
theorem oneMinusExterior (k m : Rat) (h : k+m+1≠0) :
  1-(k+1)/(k+m+1)=m/(k+m+1) := by grind

/-- Exact rational certificate of the alternating 32-term endpoint chord. -/
theorem chord32Lower :
  (115618303796286630296088367407502843103729180933456896200616 : Rat) /
      56835604212022661648529751805618532928638160228729248046875 > 203/100 := by grind

#print axioms productEdge
#print axioms rankComplement
#print axioms chord32Lower
end Bgs.RectangularApertureHaar
