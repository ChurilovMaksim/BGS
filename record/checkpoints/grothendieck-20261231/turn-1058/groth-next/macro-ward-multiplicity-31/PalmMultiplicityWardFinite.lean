import Lean

/-! Bounded rational algebra only. The Palm identity, analytic limits,
interlacing, and probability assertions are not formalized. -/
namespace Bgs.PalmMultiplicityWardFinite

theorem isolatedBracketCleared (h H t : Rat) :
  4*(h*H*(H^2+t^2)-H^2*(h^2+t^2)) + 2*(H-h)^2*(H^2+t^2)
  = 2*(H^2-h^2)*(H^2-t^2) := by grind

theorem firstMultiplicity (q u : Rat) (hq : q^2+u^2 ≠ 0) (hu : 1+u^2 ≠ 0) :
 ((q^2+u^2)/(1+u^2)) * (2*(1-q^2)*(1-u^2)/((q^2+u^2)*(1+u^2)))
 = 2*(1-q^2)*(1-u^2)/(1+u^2)^2 := by grind

theorem ratioDerivativeNumerator (q u : Rat) :
  2*u*(1+u^2)-2*u*(q^2+u^2) = 2*u*(1-q^2) := by grind

theorem primitiveDerivativeNumerator (u : Rat) :
  (1+u^2)-u*(2*u)=1-u^2 := by grind

theorem finiteBareLabelMass : (4*8+9 : Nat)=41 := by decide

theorem towerMeanMultiplicityCleared : (8*41 : Nat)=40*41/5 := by decide

#print axioms isolatedBracketCleared
#print axioms firstMultiplicity
#print axioms ratioDerivativeNumerator
#print axioms primitiveDerivativeNumerator
#print axioms finiteBareLabelMass
#print axioms towerMeanMultiplicityCleared
end Bgs.PalmMultiplicityWardFinite
