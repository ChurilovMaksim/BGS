import Lean

/-! Bounded rational algebra only. The holonomy estimates, Sylvester inverse,
Fredholm/chiral dimension, geometric operator estimates, and trace norms are analytic. -/
namespace Bgs.AntiSwapFluxFinite

theorem parityImbalance (d : Rat) : d*(d+1)/2-d*(d-1)/2=d := by grind

theorem apertureMargin : (2000-300-400 : Nat)=1300 := by decide

theorem productArcMargin : (7*20 : Nat)=140 := by decide

theorem shortBlockAlgebra (k r c : Rat) (h : c=1-r) :
  k-r*k*r=c*k+r*k*c := by grind

theorem geometricRecurrenceStep (a b l e f : Rat) (hle : a=l*b+e) :
  a+l*f=l*(b+f)+e := by grind

theorem sylvesterScalar (a b r l : Rat) : b*r-l*r*a=(b-l*a)*r := by grind

theorem chiralCrossExpanded (a b c d : Rat) :
  (a-d)^2+(b+c)^2=(a*a+b*b)+(c*c+d*d)+2*(b*c-a*d) := by grind

theorem twoSquareGap (a b : Rat) : 2*(a*a+b*b)-(a+b)^2=(a-b)^2 := by grind

#print axioms parityImbalance
#print axioms apertureMargin
#print axioms productArcMargin
#print axioms shortBlockAlgebra
#print axioms geometricRecurrenceStep
#print axioms sylvesterScalar
#print axioms chiralCrossExpanded
#print axioms twoSquareGap
end Bgs.AntiSwapFluxFinite
