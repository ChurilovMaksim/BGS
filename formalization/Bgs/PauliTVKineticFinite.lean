import Lean

/-! Bounded rational algebra for spectral-shell cost and the scalar TV
interpolation budget. Infinite-dimensional CAR, POVM and Fisher results are analytic. -/
namespace Bgs.PauliTVKineticFinite

theorem oddShell (m j : Rat) :
  (m+j)^2 - (m-j+1)^2 = (2*m+1)*(2*j-1) := by grind

theorem evenCost (N s : Rat) :
  2*N*s^2 = N*(2*s)^2/2 := by grind

theorem oddCost (N s : Rat) :
  2*N*s^2+N*(2*s+1) = N*((2*s+1)^2+1)/2 := by grind

theorem convexChord (r t : Rat) (ht : 0 ≤ t) (ht' : t ≤ 1) :
  (r+t)^2 ≤ (1-t)*r^2+t*(r+1)^2 := by
  have h := Rat.mul_nonneg ht (show 0 ≤ 1-t by grind)
  grind

theorem chargeDifference (d n occ : Rat) : (d-occ)-(n-occ)=d-n := by grind

theorem midpointIntegralAlgebra (a c : Rat) :
  2*(c+a/2)=2*c+a := by grind

theorem shellInduction (N s : Rat) :
  2*N*s^2+2*N*(2*(s+1)-1)=2*N*(s+1)^2 := by grind

#print axioms oddShell
#print axioms evenCost
#print axioms oddCost
#print axioms convexChord
#print axioms chargeDifference
#print axioms midpointIntegralAlgebra
#print axioms shellInduction
end Bgs.PauliTVKineticFinite
