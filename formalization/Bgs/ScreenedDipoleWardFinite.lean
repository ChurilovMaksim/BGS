import Lean

/-! Scoped finite algebraic kernels for the screened dipole Ward transfer.
No weak convergence, distributional differential equation, ergodic theorem,
DLR characterization, or native spectral estimate is formalized here. -/
namespace Bgs.ScreenedDipoleWardFinite

/-- Boundary-safe antisymmetric weighted dipoles reproduce a zero-sum row
    after multiplication by the nonzero sum of the weights. -/
theorem weightedDipoleThree (f g h a b c : Rat) (hf : f+g+h=0) :
    (f*b-a*g)+(f*c-a*h) = f*(a+b+c) := by grind

/-- The subtracted tail's common center term cancels, even for signed displacements. -/
theorem centerRegroup (f g h a b c z : Rat) (hf : f+g+h=0) :
    f*a+g*b+h*c = f*(a-z)+g*(b-z)+h*(c-z) := by grind

/-- Cleared-denominator identity for the absolutely summable reciprocal difference. -/
theorem reciprocalDifference (x y : Rat) : y+(x-y)=x := by grind

/-- The compensator cancels the exact total displacement before tail estimation. -/
theorem reservoirBalanceCleared (S chi a b c T : Rat) (hT : T=a+b+c) :
    T*(chi*S) - chi*S*a - chi*S*b - chi*S*c = 0 := by grind

/-- Only the identical *label* is subtracted from the reservoir's ordered sum. -/
theorem orderedKernelThree (a b c u v w : Rat) :
    (a+b+c+u+u+v+v+w+w)-(a+b+c) = 2*(u+v+w) := by grind

/-- The cluster collision test's own derivative and the spectator derivatives. -/
theorem collidingPairDerivative (m : Rat) : 2+(m-2)=m := by grind

/-- The coefficient in the full collision test has the positive beta-two factor. -/
theorem clusterCoefficient (m : Rat) :
    m*(m-1)+m*m*(m-1)=m*(m-1)*(m+1) := by grind

theorem clusterCoefficientPos (m : Rat) (hm : 2≤m) :
    0<m*(m-1)*(m+1) := by
  have h1 : 0 < m := by grind
  have h2 : 0 < m-1 := by grind
  have h3 : 0 < m+1 := by grind
  exact Rat.mul_pos (Rat.mul_pos h1 h2) h3

/-- A signed atom's integrated step and its endpoint correction telescope. -/
theorem stepAtomBoundary (a invL invY : Rat) :
    a*invL + a*(invY-invL) = a*invY := by grind

end Bgs.ScreenedDipoleWardFinite

#print axioms Bgs.ScreenedDipoleWardFinite.weightedDipoleThree
#print axioms Bgs.ScreenedDipoleWardFinite.centerRegroup
#print axioms Bgs.ScreenedDipoleWardFinite.reciprocalDifference
#print axioms Bgs.ScreenedDipoleWardFinite.reservoirBalanceCleared
#print axioms Bgs.ScreenedDipoleWardFinite.orderedKernelThree
#print axioms Bgs.ScreenedDipoleWardFinite.collidingPairDerivative
#print axioms Bgs.ScreenedDipoleWardFinite.clusterCoefficient
#print axioms Bgs.ScreenedDipoleWardFinite.clusterCoefficientPos
#print axioms Bgs.ScreenedDipoleWardFinite.stepAtomBoundary
