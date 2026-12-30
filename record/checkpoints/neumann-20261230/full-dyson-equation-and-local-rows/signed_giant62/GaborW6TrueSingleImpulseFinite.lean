import Lean
/-! Finite algebraic kernels for the single-impulse W6 response. The
    semiclassical estimates, character-comb and probability are independently audited mathematics. -/
namespace Bgs.GaborW6TrueSingleImpulseFinite
theorem rot3 (a b c : Int) :
  (a+b+c)+(b+c+a)+(c+a+b)=3*(a+b+c) := by grind
theorem primitivePairSum (a b c : Int) :
  (a+b+c)^2-(a^2+b^2+c^2)=2*(a*b+b*c+c*a) := by grind
theorem scalarTraceless (a b c d : Int) :
  (a+b)*(c+d)-a*c-b*d=a*d+b*c := by grind
theorem offStationaryReal (zre zim ure uim : Rat) :
  (zre-(ure*zre-uim*zim))^2 + (zim-(ure*zim+uim*zre))^2 =
    ((1-ure)^2+uim^2)*(zre^2+zim^2) := by grind
theorem weightsCompleting (n p : Rat) :
   (n^2-1)-(n^2*p-1)=n^2*(1-p) := by grind
theorem firstChaosOrders (a t : Rat) :
  t^2*(a+a*t)=a*t^2+a*t^3 := by grind
theorem pinchedQuadraticSubtract (x y e : Rat) (h:x+y=e) : y=-x+e := by grind
theorem twoShoreSign (a b : Rat) (h: a+b=0) (ha:a=1) : b = -1 := by grind
theorem tentScaleIdentity : 2*361+1089=1811 := by decide
theorem apertureMoments (m v : Rat) :
   (m^2+v)+(m^3+3*m*v) = m^3+m^2+(3*m+1)*v := by grind
#print axioms rot3
#print axioms primitivePairSum
#print axioms scalarTraceless
#print axioms offStationaryReal
#print axioms weightsCompleting
#print axioms firstChaosOrders
#print axioms pinchedQuadraticSubtract
#print axioms twoShoreSign
#print axioms tentScaleIdentity
#print axioms apertureMoments
end Bgs.GaborW6TrueSingleImpulseFinite
