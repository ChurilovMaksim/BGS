import Lean

/-! Scoped finite event algebra for the strictly convex density response.
No determinantal process theorem, functional analysis, or weak native limit is formalized. -/
namespace Bgs.BoundedWardLaplaceVoidPinFinite

/-- Inclusion-exclusion of the two empty-strip events on the empty core. -/
theorem voidSecondDifference (none left right both : Rat) :
 (none+left+right+both)-2*none-left-right+none=both := by grind

/-- Under stationarity the two length-d empty unions have equal mass. -/
theorem stationaryVoidConvex (vsmall vmid vbig p q : Rat)
   (h1 : vsmall-vmid=p) (h2 : vmid-vbig=q) :
   vsmall-2*vmid+vbig=p-q := by grind

/-- Strict monotonicity pins the mean-density inequality when the chain closes. -/
theorem closedPinChain (a b c : Rat) (hab : a≤b) (hbc : b≤c) (hca : c≤a) : a=b ∧ b=c := by grind

/-- A strictly positive two-strip mass excludes equality in midpoint convexity. -/
theorem strictMidpoint (x y z p : Rat) (hp : 0<p) (h : x-2*y+z=p) : 2*y<x+z := by grind

/-- A signed scalar error bounded above by a positive tail. -/
theorem scalarTailBound (a b c : Rat) (h : a-b≤c) : a≤b+c := by grind

end Bgs.BoundedWardLaplaceVoidPinFinite
#print axioms Bgs.BoundedWardLaplaceVoidPinFinite.voidSecondDifference
#print axioms Bgs.BoundedWardLaplaceVoidPinFinite.stationaryVoidConvex
#print axioms Bgs.BoundedWardLaplaceVoidPinFinite.closedPinChain
#print axioms Bgs.BoundedWardLaplaceVoidPinFinite.strictMidpoint
#print axioms Bgs.BoundedWardLaplaceVoidPinFinite.scalarTailBound
