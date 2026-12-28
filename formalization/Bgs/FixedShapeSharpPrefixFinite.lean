import Std
/-! Finite arithmetic dimension inequalities for the fixed-shape
trigonometric moment prefix theorem. The Vandermonde rank itself,
smooth-chart nullity and implicit function theorem are not formalized. -/
namespace Bgs.FixedShapeSharpPrefixFinite

/-- Sufficient prefix has at least N+2 real rows, including mass. -/
theorem rowsSufficient (N : Nat) :
    N+2 ≤ 2*(N/2+1)+1 := by omega

/-- No shared-node rotations: the dimension cost of adding the origin
after normalization remains strictly below the simplex dimension. -/
theorem disjointDim (N M D : Nat) (hN : 2≤N)
    (hM : M≤N) (hD : N+2≤D) :
    N+M-min (N+M) D ≤ N-2 := by omega

/-- If the homogeneous kernel has a normalized solution, taking the
affine section and adding one origin parameter does not exceed this
homogeneous dimension. -/
theorem normalizedPlusOrigin (t N : Nat) (ht : 1≤t)
    (hN : 2≤N) (h : t≤N-2) :
    (t-1)+1 < N-1 := by omega

/-- Partial intersections at only finitely many relative rotations. -/
theorem partialDim (N M D r : Nat) (hN : 2≤N)
    (hM : M≤N) (hD : N+2≤D) (hr : r<N) :
    max r (N+M-D) ≤ N-1 := by omega

theorem normalizedFixedRotation (t N : Nat) (hN : 2≤N)
    (h : t≤N-1) : t-1 ≤ N-2 := by omega

/-- The arithmetic feature length at the critical smaller odd prefix. -/
theorem oddCritical (N : Nat) (h : N%2=1) : 2*(N/2)+1=N := by omega

/-- The even critical prefix has one more real row than nodes. -/
theorem evenCritical (N K : Nat) (h : N=2*K) :
    2*K+1=N+1 := by omega

/-- Every smaller even prefix already has fewer real rows than nodes. -/
theorem smallerEven (N K k : Nat) (h : N=2*K) (hk:k<K) :
    2*k+1<N := by omega

end Bgs.FixedShapeSharpPrefixFinite
#print axioms Bgs.FixedShapeSharpPrefixFinite.rowsSufficient
#print axioms Bgs.FixedShapeSharpPrefixFinite.disjointDim
#print axioms Bgs.FixedShapeSharpPrefixFinite.normalizedPlusOrigin
#print axioms Bgs.FixedShapeSharpPrefixFinite.partialDim
#print axioms Bgs.FixedShapeSharpPrefixFinite.normalizedFixedRotation
#print axioms Bgs.FixedShapeSharpPrefixFinite.oddCritical
#print axioms Bgs.FixedShapeSharpPrefixFinite.evenCritical
#print axioms Bgs.FixedShapeSharpPrefixFinite.smallerEven
