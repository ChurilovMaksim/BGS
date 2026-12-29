import Lean

/-! Exact finite arithmetic ingredients in the conditional form-factor inverse theorem.
This does not formalize singular values, spectral measures, or weak convergence. -/
namespace Bgs.NativeNyquistInverseRigidityFinite

theorem threeUnitDeficitCoordinate (x y z : Rat) :
   3*(x^2+y^2+z^2)-(x+y+z)^2=(x-y)^2+(x-z)^2+(y-z)^2 := by grind

theorem chronologicalQuadratic (k x b : Rat) :
   (k+1)^2*x+k^2*x-2*k*(k+1)*b = x+2*k*(k+1)*(x-b) := by grind

theorem exactOrbitEnvelope (k : Nat) :
  (k+1)*(k+1)-k*k=2*k+1 := by
   have h : (k+1)*(k+1) = k*k+(2*k+1) := by grind
   omega

theorem secondBandPositivity (l₀ l₁ l₂ err : Rat)
 (h : 0 ≤ l₂) (hep : l₂ ≤ -2*l₀+3*l₁+err) : 2*l₀ ≤ 3*l₁+err := by grind

theorem weightedDistanceScan (v : Rat) :
   2*(v/2+(1/2-v))-1/2=1/2-v := by grind

theorem peakDeficitDecomposition (A m t : Rat) :
   32*A-t=32*(A-m)+(32*m-t) := by grind

theorem propagationMassPolynomial (k : Rat) :
   1/2+4*(k*(k+1)/2)=(2*k+1)^2/2 := by grind

theorem middleWeightIdentity (s : Rat) :
  32*(1/2-s)-16*(1-4*s)^2=16*(6-16*s)*s := by grind

end Bgs.NativeNyquistInverseRigidityFinite
