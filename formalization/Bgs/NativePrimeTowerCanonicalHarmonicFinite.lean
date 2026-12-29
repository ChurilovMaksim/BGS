import Lean

/-! Exact finite arithmetic of the common clock coupling, transport charges
and 41-adic triangular window. The unbounded asymptotic argument is in prose. -/
namespace Bgs.NativePrimeTowerCanonicalHarmonicFinite
theorem bernoulliKernelDefect (x:Rat) : 1-x*x=(1-x)*(1+x) := by grind
theorem chronologicalRescale (a z r:Rat) :
   (a*r)^2+26*(a*r)*(z*r^2)+(11:Rat)/2*(z*r^2)^2 =
   a^2*r^2+26*a*z*r^3+(11:Rat)/2*z^2*r^4 := by grind
theorem minCostPartition (a b c:Rat): a+(b+c)=(a+b)+c := by grind
theorem arrivingCapLoss (s R x:Rat) (h:0≤x) (w:s≤R) : x*s≤x*R := by
   have q : 0≤R-s := by grind
   have e := Rat.mul_nonneg h q
   grind
theorem highRowCube (s c:Rat) : s*(s*c)=s^2*c := by grind
theorem symmetricMoveGain (r z a:Rat) :
    (r+z)*(r+z)+a*a-r*r=2*r*z+z*z+a*a := by grind
theorem layerDifference (p q:Rat) : p*p*q*q-q*q=(p*p-1)*q*q := by grind
theorem clockOverlapSupport : (41:Nat)%20=1 := by decide
theorem trueBare41Constant : 157511996=7245215*4+128531136 := by decide
theorem seamFloor : 41=8*5+1 := by decide
#print axioms bernoulliKernelDefect
#print axioms chronologicalRescale
#print axioms minCostPartition
#print axioms arrivingCapLoss
#print axioms highRowCube
#print axioms symmetricMoveGain
#print axioms layerDifference
#print axioms clockOverlapSupport
#print axioms trueBare41Constant
#print axioms seamFloor
end Bgs.NativePrimeTowerCanonicalHarmonicFinite
