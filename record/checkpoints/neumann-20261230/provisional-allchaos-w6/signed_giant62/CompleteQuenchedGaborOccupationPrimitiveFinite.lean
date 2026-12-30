import Lean
/-! Exact finite proof kernels; analytic return-character/cluster estimates are in the signed source. -/
namespace Bgs.CompleteQuenchedGaborOccupationPrimitiveFinite
theorem threeReturns (c x y : Rat) : (1+c*(2*x+y))-2*(1+c*x)+1=c*y := by grind
theorem scalarLinear (t a b : Rat) : (1+t*a)*(1+t*b)-1-t*(a+b)=t^2*a*b := by grind
theorem nuclearColumn (a b c d : Int) : (a+b)+(c+d)=a+b+c+d := by grind
theorem conjugateClock (a b c : Rat) : (a+b+c)+(b+c+a)+(c+a+b)=3*(a+b+c) := by grind
theorem positiveDifference (a b : Rat) : a^2-2*a*b+b^2=(a-b)^2 := by grind
theorem cluster2 (a b c : Rat) : (1+a)*(1+b)*(1+c)-1-(a+b+c)=a*b+a*c+b*c+a*b*c := by grind
theorem varianceFiber (x y u v : Rat) : x^2+y^2+u^2+v^2-2*(x*u+y*v)=(x-u)^2+(y-v)^2 := by grind
theorem twoShoreWeyl (aq ap bq bp vq vp : Int) :
 (aq*vp-ap*vq)+((aq+vq)*(-bp)-(ap+vp)*(-bq)) =
 aq*vp-ap*vq-aq*bp-vq*bp+ap*bq+vp*bq := by grind
#print axioms threeReturns
#print axioms scalarLinear
#print axioms nuclearColumn
#print axioms conjugateClock
#print axioms positiveDifference
#print axioms cluster2
#print axioms varianceFiber
#print axioms twoShoreWeyl
end Bgs.CompleteQuenchedGaborOccupationPrimitiveFinite
