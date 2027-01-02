import Lean

/-! Finite algebraic kernels for two-endpoint cancellation, moving Cayley, and exact shared-origin correction. -/
namespace Bgs.IntrinsicStaticEchoFinite

theorem cancelledAxes (x y v : Rat) : x*0*v=0 ∧ 0*y*v=0 := by grind
theorem normalizedLagScale (k h m : Rat) : (k*h)*h*m=k*h^2*m := by grind

theorem movingCayleyDenominator (s u d : Rat) :
  (s-u)-d*(1+s*u)=s-u-d-s*u*d := by grind

theorem determinantRelativeTwo (a b c d t u r : Rat) :
  (1-r*a*t)*(1-r*d*u)-r*b*u*(r*c*t)=
  1-r*(a*t+d*u)+r^2*t*u*(a*d-b*c) := by grind

theorem backgroundInvertibleEvenAtOldPole (u d q : Rat)
    (hp:q≠0) (hn:q=d*(1+u*u)) : u-u-d*(1+u*u)≠0 := by grind

theorem rectifyMarginal (x old coin rest : Rat) (h:rest=x-coin*old) : coin*old+rest=x := by grind

theorem sharedCoinResidualMass (a b c d e : Rat) (h:a+b=1) (j:c+d=1) :
  (a-e*c)+(b-e*d)=1-e := by grind

theorem uniformEndpointBracket (l r delta eps exact : Rat)
    (hb : l≤exact-delta) (hc : exact+delta≤r) (he : -delta≤eps) (hf:eps≤delta) :
    l≤exact+eps ∧ exact+eps≤r := by grind

theorem strongFieldErrorBudget (b k a n L : Rat) (h:b=k*a^2*n*L) :
    b^2=k^2*a^4*n^2*L^2 := by grind

theorem sameNumericalOriginCounter (center f g old width : Rat)
    (a:center-width<old) (b:old<center) (c:center+width<f)
    (d:g<center-width) : old<center ∧ center<old+width ∧ old+width<f ∧ g<old := by grind

#print axioms cancelledAxes
#print axioms normalizedLagScale
#print axioms movingCayleyDenominator
#print axioms determinantRelativeTwo
#print axioms backgroundInvertibleEvenAtOldPole
#print axioms rectifyMarginal
#print axioms sharedCoinResidualMass
#print axioms uniformEndpointBracket
#print axioms strongFieldErrorBudget
#print axioms sameNumericalOriginCounter
end Bgs.IntrinsicStaticEchoFinite
