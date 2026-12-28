import Lean

/-! Exact scalar arithmetic constituents only. No analytic Haar integration,
finite matrix trace theorem, or native unmarked BGS conclusion is asserted. -/
namespace Bgs.NativeWeakRankPortAnnealFinite

theorem traceScalar (n r h a : Rat)
    (H : (n*n-1)*a=(n*n-1)-2*r*(n-r)*h) :
    1+(n*n-1)*a=n*n-2*r*(n-r)*h := by grind

theorem rankOneCleared (n a : Rat) (H : (n+1)*a=n-1) :
    (n*n-1)*a=(n*n-1)-2*(n-1) := by grind

theorem coordinateCleared (n r alpha : Rat)
    (H : n*(n-1)*(1-alpha)=2*r*(n-r)) :
    n*(n-1)*alpha=n*(n-1)-2*r*(n-r) := by grind

theorem centeredRankBudget (n a e x base : Rat)
    (lo : -(n-1)*(1-a) ≤ e) (hi : e ≤ (n-1)*(1-a))
    (h : x=base+e) :
    base-(n-1)*(1-a) ≤ x ∧ x ≤ base+(n-1)*(1-a) := by grind

theorem affineComposition (a b x : Rat) :
    1+b*((1+a*(x-1))-1)=1+(b*a)*(x-1) := by grind

theorem retentionLower (a x : Rat) (h : a ≤ 1) :
    a*x ≤ 1+a*(x-1) := by grind

theorem retentionUpper (a x : Rat) (ha : 0 ≤ a) (hb : a ≤ 1) (hx : 0 ≤ x) :
    1+a*(x-1) ≤ 1+x := by
  have hmul := Rat.mul_le_mul_of_nonneg_right hb hx
  grind

end Bgs.NativeWeakRankPortAnnealFinite
#print axioms Bgs.NativeWeakRankPortAnnealFinite.traceScalar
#print axioms Bgs.NativeWeakRankPortAnnealFinite.rankOneCleared
#print axioms Bgs.NativeWeakRankPortAnnealFinite.coordinateCleared
#print axioms Bgs.NativeWeakRankPortAnnealFinite.centeredRankBudget
#print axioms Bgs.NativeWeakRankPortAnnealFinite.affineComposition
#print axioms Bgs.NativeWeakRankPortAnnealFinite.retentionLower
#print axioms Bgs.NativeWeakRankPortAnnealFinite.retentionUpper
