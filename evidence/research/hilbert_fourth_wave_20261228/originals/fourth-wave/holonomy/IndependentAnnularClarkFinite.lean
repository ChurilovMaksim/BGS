import Std

/-! Independent finite arithmetic of the annular Clark audit.
No formalization of Blaschke analytic identity, complex Lindeberg, or native dynamics. -/
namespace Bgs.IndependentAnnularClarkFinite

/-- Subtracting the s=0 floor leaves the two common threshold indicators.
Finite integer normalization, not separate independent endpoint phases. -/
theorem sharedFloorCount (base il ir : Int) :
    (base+il)-ir = base+(il-ir) := by omega

/-- Exponent bookkeeping for epsilon=L^{-1/17}, a=L^{-4/17}. -/
theorem balancedRate :
    (4 : Int)+3*4-17 = -1 ∧ 1-4/2 = -1 := by decide

/-- A nonnegative spectral degree at most N controls the radial estimate
after multiplying by the positive height, in cleared integer units. -/
theorem radialDegreeCap (degree N a : Nat) (h : degree ≤ N) :
    a*degree ≤ a*N := Nat.mul_le_mul_left a h

end Bgs.IndependentAnnularClarkFinite

