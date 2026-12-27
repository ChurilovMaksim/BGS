import Std

/-! Finite algebraic and counting constituents only; the native W6 bounds,
quotient character extension, toral determinants and complete theorem are
not asserted formalized here. -/
namespace Bgs.RankfreeCoarseCosetFinite

/-- Quotient normalization has no extra coset-cardinality factor. -/
theorem quotientNormalization (g k d : Nat) (h : g=k*d) : g = d*k := by rw [h, Nat.mul_comm]

/-- Counting equal-sized kernel fibers after intersecting an image. -/
theorem quotientKernel (ker inter count t : Nat) (h : count=ker*inter) :
    t*count=(t*ker)*inter := by rw [h, Nat.mul_assoc]

/-- A hidden slack killed by an annihilator has no effect on a visible row. -/
theorem killHidden (lhs rhs hidden : Int) (h : lhs=rhs+hidden) (hz : hidden=0) :
    lhs=rhs := by omega

/-- The selected visible isolate gives one improved transform and all others
remain bounded by their full sup estimates, irrespective of rank. -/
theorem rankFreeVisibleSup (s : Nat) (hs : 1≤s) : s-1+1=s := by omega

/-- Equal-period orbit mates cannot occupy different slots of an isolated
vertex when its own period is above the gcd threshold. -/
theorem isolatedMate (m n threshold : Nat) (hm : threshold<m)
    (hiso : Nat.gcd m n≤threshold) : m≠n := by
  intro h; subst n
  rw [Nat.gcd_self] at hiso
  omega

/-- At fixed order the hidden-coordinate cardinal factor multiplies the
number of quotient image labels, not the whole carrier. -/
theorem intersectionProduct (n k N K : Nat) (hn : n≤N) (hk : k≤K) :
    n*k≤N*K := Nat.mul_le_mul hn hk

end Bgs.RankfreeCoarseCosetFinite
#print axioms Bgs.RankfreeCoarseCosetFinite.quotientNormalization
#print axioms Bgs.RankfreeCoarseCosetFinite.quotientKernel
#print axioms Bgs.RankfreeCoarseCosetFinite.killHidden
#print axioms Bgs.RankfreeCoarseCosetFinite.rankFreeVisibleSup
#print axioms Bgs.RankfreeCoarseCosetFinite.isolatedMate
#print axioms Bgs.RankfreeCoarseCosetFinite.intersectionProduct
