import Lean
/-! Exact finite constituents of colored two-state compression and pinching.
No full torus Gaussian sums, small-ball asymptotics, or BGS limit formalized. -/
namespace Bgs.ColoredPlanckClusterFinite
theorem twoStateNoncentral (a d x y : Rat) :
   2*((a-(a+d)/2)^2+(d-(a+d)/2)^2+2*(x^2+y^2))=
      (a-d)^2+4*(x^2+y^2) := by grind
theorem shortGeometricCoefficient (r q : Rat) (hr:r≠0) (hq:1+q≠0) :
   1/(1+q)-1/r=(r-1-q)/(r*(1+q)) := by grind
theorem rankTwoThermalMargin (q : Rat) (hq:1+q≠0) :
    1/(1+q)-1/2=(1-q)/(2*(1+q)) := by grind
theorem projectorTracelessTrace (mu nu r : Rat) (hr:r ≠ 0):
   r*(mu-nu/r)=r*mu-nu := by grind
theorem squareMeanRemainder (u v : Rat) :
    2*(u^2+v^2)-(u+v)^2=(u-v)^2 := by grind
theorem deltaSharpChoice (b n : Nat) (h:b>n) : n+1≤b := by omega
theorem rankTwoExponentBoundary (q : Rat) (h:q≤1) : 0≤1-q := by grind
theorem peakDeficitIdentity (h v : Rat) :
   (h^2+v)-h^2=v := by grind
theorem exactCyclicPinching (a b c : Rat) :
    ((a+b+c)+(b+c+a)+(c+a+b))/3=a+b+c := by grind
theorem trueRationalPeakControl :
  1/((1:Rat)+4) < 1 := by grind
#print axioms twoStateNoncentral
#print axioms shortGeometricCoefficient
#print axioms rankTwoThermalMargin
#print axioms projectorTracelessTrace
#print axioms squareMeanRemainder
#print axioms deltaSharpChoice
#print axioms rankTwoExponentBoundary
#print axioms peakDeficitIdentity
#print axioms exactCyclicPinching
#print axioms trueRationalPeakControl
end Bgs.ColoredPlanckClusterFinite
