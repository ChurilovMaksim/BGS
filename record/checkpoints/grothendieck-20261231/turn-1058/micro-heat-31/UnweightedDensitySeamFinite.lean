import Lean

/-! Bounded algebra for kernel cancellation and exact density-seam subtraction.
No complex analysis, stationary process, or weak convergence formalized. -/
namespace Bgs.UnweightedDensitySeamFinite

theorem combinedKernel (r u v : Rat) (h : u*v=1)
    (hu : 1-r*u ≠ 0) (hv : 1-r*v ≠ 0) :
    ((1+r*u)/(1-r*u)+(1+r*v)/(1-r*v))/2
      = (1-r*r)/((1-r*u)*(1-r*v)) := by grind

theorem broadDensityCorrection (A B E Ea Eb : Rat) :
    E*(B-A)-(B*Ea-A*Eb) = B*(E-Ea)+A*(Eb-E) := by grind

theorem mixtureInterior (A B Z Ea Eb La Lb : Rat) :
    Z*(B-A)-(B*Ea-A*Eb)-(B*(La-Ea)-A*(Lb-Eb))
      = Z*(B-A)-(B*La-A*Lb) := by grind

#print axioms combinedKernel
#print axioms broadDensityCorrection
#print axioms mixtureInterior
end Bgs.UnweightedDensitySeamFinite
