import Lean

/-! Exact finite arithmetic kernels for the sub-Planck symbol Bott exclusion.
The coherent frame estimates, inverse heat approximation, global lift and
functional-calculus homotopy remain analytic. -/
namespace Bgs.SubplanckSymbolBottFinite

/-- The actual hyperbolic cohomology action S transpose has no fixed
integer winding vector except zero. -/
theorem catWinding (x y : Int) (hx : x = 3*x+2*y) (hy : y = 4*x+3*y) :
    x=0 ∧ y=0 := by omega

/-- The inverse homology action likewise has only the zero fixed winding. -/
theorem inverseCatWinding (x y : Int) (hx : x = 3*x-2*y) (hy : y = -4*x+3*y) :
    x=0 ∧ y=0 := by omega

/-- Exact rational-scale arithmetic for inverse-heat truncation:
k=l+1, delta=u/v. The strict condition k(1-2delta)>delta
is exactly the strict decay of the remainder exponent. -/
theorem heatRemainderExponent (k u v : Int)
    (h : k*(v-2*u)>u) : k*v>(2*k+1)*u := by
  rw [Int.mul_sub, ← Int.mul_assoc] at h
  rw [Int.add_mul, Int.one_mul]
  rw [Int.mul_comm k 2] at h
  exact by omega

/-- A lifted phase branch near a unique integer multiple which also
contains the zero mean has integer center zero. -/
theorem zeroLiftBranch (k : Int) (h1 : -1<k) (h2 : k<1) : k=0 := by omega

end Bgs.SubplanckSymbolBottFinite

#print axioms Bgs.SubplanckSymbolBottFinite.catWinding
#print axioms Bgs.SubplanckSymbolBottFinite.inverseCatWinding
#print axioms Bgs.SubplanckSymbolBottFinite.heatRemainderExponent
#print axioms Bgs.SubplanckSymbolBottFinite.zeroLiftBranch
