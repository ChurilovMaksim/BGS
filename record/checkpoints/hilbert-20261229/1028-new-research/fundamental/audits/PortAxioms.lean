import Lean
/-! Finite core: rank-one affine determinant; stability of the physical
count collar under a spectrally continuous approximation; volume exponents. -/
namespace Bgs.SmallPortCapacityFinite

theorem affineRankOneDet (a b c d u v s t z : Rat) :
 (a+z*u*s)*(d+z*v*t)-(b+z*u*t)*(c+z*v*s)
 = (a*d-b*c)+z*(u*s*d+a*v*t-u*t*c-b*v*s) := by grind

/-- The diagonal two-channel perturbation is quadratic, hence cannot
legitimately be replaced by a single affine characteristic threshold. -/
theorem rankTwoSecondDifference (x : Rat) :
 ((x+2)*(x+2)-2*((x+1)*(x+1))+x*x)=2 := by grind

/-- Units are integer subdivisions; a full cell is 10d and the matching
uncertainty at a proxy eigenangle is at most d. -/
theorem interiorCaptured (d x y a t b : Int) (hd : 0<d)
 (ho : a≤t ∧ t≤a+10*d) (hy : a+20*d≤y ∧ y≤a+b-20*d)
 (hc : -d≤x-y ∧ x-y≤d) : t<x ∧ x<t+b := by omega

theorem recenteredProxy (d x y c a t : Int)
 (ho : a≤t ∧ t≤a+10*d) (hc : -d≤x-y ∧ x-y≤d)
 (hm : -5*d≤y-c ∧ y-c≤5*d) :
 -16*d≤(x-t)-(c-a) ∧ (x-t)-(c-a)≤16*d := by omega

theorem coverCodimension (s k : Nat) (h : s+2<k) :
 0<k-(s+2) ∧ k-(s+2)+(s+1)+1=k := by omega

end Bgs.SmallPortCapacityFinite
#print axioms Bgs.SmallPortCapacityFinite.affineRankOneDet
#print axioms Bgs.SmallPortCapacityFinite.rankTwoSecondDifference
#print axioms Bgs.SmallPortCapacityFinite.interiorCaptured
#print axioms Bgs.SmallPortCapacityFinite.recenteredProxy
#print axioms Bgs.SmallPortCapacityFinite.coverCodimension
