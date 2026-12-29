import Lean
/-! Exact finite ingredients of sparse two-pile surgery and simultaneous
all-clock bounds. No probability, infinite limiting process, or semiclassical
trace estimate is asserted in this file. -/
namespace Bgs.NativeSparseAllClockComparabilityFinite

theorem two_pile_sum (r s u a b : Rat) (h : r*a+s*b=0) :
 r*(u+a)+s*(u+b)=(r+s)*u := by grind

theorem counterrotating (r s b a : Rat) (h : s*b=r*a) :
 r*a+s*(-b)=0 := by grind

theorem centroid (a b r s : Rat) (h : a+b=r+s) (t : Rat) :
 (a+b)*t=(r+s)*t := by rw [h]

theorem cubic_displacement_budget (h d z : Rat) (hz : z=h*d) :
 d*z*z=h*h*d*d*d := by grind

theorem variance_complete_real (b c x y r : Rat) (hh : x*x+y*y=1) :
 (b+r*c*x)*(b+r*c*x)+(r*c*y)*(r*c*y)+r*r*(1-c*c)
 =b*b+2*b*r*c*x+r*r := by grind

theorem sector_mass_diff (a b : Rat) :
 a*a-b*b=(a-b)*(a+b) := by grind

theorem retained_label_charge (k theta new : Int) (h : new=theta) :
 k*new=k*theta := by rw [h]

theorem zero_sum_plane (a b : Rat)
 (t : ∀ x y : Rat, x+y=0 → a*x+b*y=0) : a=b := by
 have := t 1 (-1) (by grind)
 grind

theorem modal_sqrt_threshold (v c e rem : Rat) (c1 : e≤rem) (c2 : v-c≤e) :
 v≤c+rem := by grind

theorem exact_local_tv_union (p before after cap : Rat)
 (h : p ≤ before+after) (a : before≤cap) (b : after≤cap) : p≤2*cap := by grind

end Bgs.NativeSparseAllClockComparabilityFinite
#print axioms Bgs.NativeSparseAllClockComparabilityFinite.two_pile_sum
#print axioms Bgs.NativeSparseAllClockComparabilityFinite.counterrotating
#print axioms Bgs.NativeSparseAllClockComparabilityFinite.centroid
#print axioms Bgs.NativeSparseAllClockComparabilityFinite.cubic_displacement_budget
#print axioms Bgs.NativeSparseAllClockComparabilityFinite.variance_complete_real
#print axioms Bgs.NativeSparseAllClockComparabilityFinite.sector_mass_diff
#print axioms Bgs.NativeSparseAllClockComparabilityFinite.retained_label_charge
#print axioms Bgs.NativeSparseAllClockComparabilityFinite.zero_sum_plane
#print axioms Bgs.NativeSparseAllClockComparabilityFinite.modal_sqrt_threshold
#print axioms Bgs.NativeSparseAllClockComparabilityFinite.exact_local_tv_union
