import Lean

/-! Finite calibration, phase anchoring, and cycle obstructions in controlled spectral tomography, not Livsic or the stationary trace theorem. -/
namespace Bgs.NativeControlledPeriodicCharacterFinite

theorem commonPhaseRatio (s x y : Rat) : s*x*y=s*y*x := by grind

theorem onePointDifference (g x y:Rat) : g*y-g*x=g*(y-x) := by grind

theorem projectiveAnchor (m p q r a b : Int) :
 (p+m*a-(q+m*b))-m*(r+a-b)=p-q-m*r := by grind

theorem independentClockConvention (m a b:Int) : m*a-m*b=m*(a-b) := by grind

theorem threePointHolonomy (u v w a b c:Int) :
 (u-v+a)+(v-w+b)+(w-u+c)=a+b+c := by grind

theorem anchoredTriple (c g h i:Int) :
 (c+g-h)+(c+h-i)+(c+i-g)-3*c=0 := by grind

theorem obstructingSite (a b c d:Int) (h:a+b+c=0) : (a+d)+b+c=d := by grind

theorem geometricCrossError (x y g e f:Rat) : (g*x+e)*y-(g*y+f)*x=e*y-f*x := by grind

#print axioms commonPhaseRatio
#print axioms onePointDifference
#print axioms projectiveAnchor
#print axioms independentClockConvention
#print axioms threePointHolonomy
#print axioms anchoredTriple
#print axioms obstructingSite
#print axioms geometricCrossError
end Bgs.NativeControlledPeriodicCharacterFinite
