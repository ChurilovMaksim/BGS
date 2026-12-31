import Lean
/-! Exact finite gates for nonlinear stationary colored time filtering and local clusters.
No spectral probability or asymptotic assertion is obtained merely from these gates. -/
namespace Bgs.FilteredColoredNonlinearClusterFinite
theorem quarterRetained (x y z : Rat) :
   (x^2+(y/2)^2+(z/2)^2)-(x^2+y^2+z^2)/4=3*x^2/4 := by grind
theorem twoCenterVariance (x y : Rat) :
    (x-(x+y)/2)^2+(y-(x+y)/2)^2=(x-y)^2/2 := by grind
theorem boundedSeparation (d e delta : Rat) (h:e<=d/8) (hh:delta<d/4)
    (hd:0<d) : delta<d-2*e := by grind
theorem zeroSumMeanCentered (a b c : Rat) :
  a-(a+b+c)/3+(b-(a+b+c)/3)+(c-(a+b+c)/3)=0 := by grind
theorem physicalUnitaryChords (a b c d : Int) :
   (a*c+b*d)^2+(a*d-b*c)^2=(a^2+b^2)*(c^2+d^2) := by grind
theorem radialDensityLowerCleared (y A : Rat) :
     A*(1+y)-A=A*y := by grind
theorem trueMatchingVariance (p a b : Rat) :
   p*a^2+(1-p)*b^2-(p*a+(1-p)*b)^2=p*(1-p)*(a-b)^2 := by grind
theorem doubletOffdiagCovariance (a b d : Rat) :
   ((a-d)^2+4*b^2)/2=(a-(a+d)/2)^2+(d-(a+d)/2)^2+2*b^2 := by grind
theorem clusterGraphFloor (x n : Nat) (hh:2*x ≤ n) : x≤n := by omega
#print axioms quarterRetained
#print axioms twoCenterVariance
#print axioms boundedSeparation
#print axioms zeroSumMeanCentered
#print axioms physicalUnitaryChords
#print axioms radialDensityLowerCleared
#print axioms trueMatchingVariance
#print axioms doubletOffdiagCovariance
#print axioms clusterGraphFloor
end Bgs.FilteredColoredNonlinearClusterFinite
