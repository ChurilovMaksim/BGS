import Lean
/-! Finite signed normal-form and stochastic-row algebra for the real canonical bridge.
Native logarithmic spreading and unbounded kernel estimates are in the proof text. -/
namespace Bgs.RealNoiseCenteredBridgeFinite
theorem gaugeFour (x0 x1 x2 x3 : Rat) :
    x0-((3*x0+2*x1+x2)/4)+((3*x1+2*x2+x3)/4)=(x0+x1+x2+x3)/4 := by grind
-- Arbitrary two-row product mixer. Both marginals survive although entries
-- depend on the very same realization or even come from the same row.
theorem productPairedDrift (p q u v s t : Rat) :
    p*q*(u-s)+p*(1-q)*(u-t)+(1-p)*q*(v-s)+(1-p)*(1-q)*(v-t)
     = p*u+(1-p)*v-(q*s+(1-q)*t) := by grind
theorem productPairedSecond (p q u v s t : Rat) :
    p*q*(u-s)^2+p*(1-q)*(u-t)^2+(1-p)*q*(v-s)^2+(1-p)*(1-q)*(v-t)^2
    =p*u^2+(1-p)*v^2+q*s^2+(1-q)*t^2-2*(p*u+(1-p)*v)*(q*s+(1-q)*t) := by grind
theorem centeredSignedNotAbsolute (u : Rat) : u/2+(-u)/2=0 := by grind
theorem rowVarianceFactor (a b p : Rat) :
    p*a^2+(1-p)*b^2-(p*a+(1-p)*b)^2=p*(1-p)*(a-b)^2 := by grind
theorem shiftSquareIdentity (a b c : Int) :
    2*(a^2+b^2+c^2)-2*(a*b+b*c+c*a)=(a-b)^2+(b-c)^2+(c-a)^2 := by grind
theorem equalRowIncludesDiagonal (p k00 k01 k10 k11 : Rat) :
   p^2*k00+p*(1-p)*k01+(1-p)*p*k10+(1-p)^2*k11
   =p*(p*k00+(1-p)*k01)+(1-p)*(p*k10+(1-p)*k11) := by grind
#print axioms gaugeFour
#print axioms productPairedDrift
#print axioms productPairedSecond
#print axioms centeredSignedNotAbsolute
#print axioms rowVarianceFactor
#print axioms shiftSquareIdentity
#print axioms equalRowIncludesDiagonal
end Bgs.RealNoiseCenteredBridgeFinite
