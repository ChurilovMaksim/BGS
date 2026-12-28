import Lean

/-! Finite algebraic kernels only. Smooth symplectic group generation, angular
transport, operator limits and the full gap are not formalized. -/
namespace Bgs.GeneralSymplecticTorusGapFinite

theorem bridgeShift (a h v : Int) (ha : h≠0) (hv : v≠0) :
  a+h ≠ a ∧ v+h ≠ h := by omega

/-- Products of independent pure-mode blockers cannot create a mixed bracket. -/
theorem zeroCross (a b : Int) : a*0-0*b=0 := by simp

/-- Algebra of the first bracket step after adding a same-vector adjustment. -/
theorem nonzeroPairingStep (x y : Int) (hy : y≠0) (h : x=0) : y-x≠0 := by omega

/-- A reciprocal stretch can move a strict ratio sector across equality. -/
theorem stretchSector :
  (1/3 : Rat)<1 ∧ (3 : Rat)*(1/3)>1/3 := by native_decide

end Bgs.GeneralSymplecticTorusGapFinite
