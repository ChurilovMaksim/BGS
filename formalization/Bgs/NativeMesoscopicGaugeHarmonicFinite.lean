import Lean

/-! Exact low-period primitive, residual and scale arithmetic for the
single-gauge proof. No asymptotic claim follows from these identities alone. -/
namespace Bgs.NativeMesoscopicGaugeHarmonicFinite
theorem triangularPrimitive3 (a b c:Rat) :
 ((2*a+b)/3-(2*b+c)/3)=a-(a+b+c)/3 := by grind
theorem telescopingThree (g0 g1 g2 g3:Rat):
 (g0-g1)+(g1-g2)+(g2-g3)=g0-g3 := by grind
theorem averagedWindow (a b c d:Rat): (a+b+c+b+c+d)/2=(a+b+c)/2+(b+c+d)/2 := by grind
theorem relativeRemainderSplit (s d l a:Rat) (h:a=d+l):
 s*a-s*d=s*l := by grind
theorem doubleEndpointIntegral (s:Rat): (s*s)/2+s*s/2=s*s := by grind
theorem scalarNormProduct (a b c:Rat):
 (a*b*c)*(a*b*c)=(a*a)*(b*b)*(c*c) := by grind
theorem chronologicalExponent (x:Rat): (x*x*x)*(x*x*x)=x^6 := by grind
theorem shorterWindowSquare (x y:Rat): (x*y)*(x*y)=(x*x)*(y*y) := by grind
theorem filterSwitch (r k n:Rat) (h:r*k=n) : r*k*k=n*k := by grind
theorem zeroKick (x:Rat): x*0+x*0*0=0 := by grind
#print axioms triangularPrimitive3
#print axioms telescopingThree
#print axioms averagedWindow
#print axioms relativeRemainderSplit
#print axioms doubleEndpointIntegral
#print axioms scalarNormProduct
#print axioms chronologicalExponent
#print axioms shorterWindowSquare
#print axioms filterSwitch
#print axioms zeroKick
end Bgs.NativeMesoscopicGaugeHarmonicFinite
