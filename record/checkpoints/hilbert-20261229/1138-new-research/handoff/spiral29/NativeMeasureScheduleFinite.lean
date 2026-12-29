import Std
/-! Ordered finite block bookkeeping. Does not formalize infinite-dimensional entropy or the path LDP. -/
namespace Bgs.MeasureSchedule
theorem retained_lap (full kept lost k n d : Int)
    (h : full ≤ kept + lost) (h1 : lost ≤ k - (n-d)) :
    full ≤ kept + k - (n-d) := by omega
theorem proper_half (n d : Nat) (hd : d+d ≤ n) : n ≤ 2*(n-d) := by omega
theorem clipped_segment (a b c d : Int) :
    (c-b)+(b-a)+(d-c)=d-a := by omega
theorem cyclic_increment (z a b c : Int) :
    ((z-b)-(a-b)) - (c-a) = z-c := by omega
theorem positive_rate_union (j1 j2 i1 i2 : Nat)
    (h1 : i1 ≤ j1) (h2 : i2 ≤ j2) : i1+i2 ≤ j1+j2 := by omega
theorem coarsening_cost (small1 small2 coarse budget : Nat)
    (h : coarse ≤ small1+small2) (h' : small1+small2 ≤ budget) : coarse ≤ budget := by omega
end Bgs.MeasureSchedule
#print axioms Bgs.MeasureSchedule.retained_lap
#print axioms Bgs.MeasureSchedule.proper_half
#print axioms Bgs.MeasureSchedule.clipped_segment
#print axioms Bgs.MeasureSchedule.cyclic_increment
#print axioms Bgs.MeasureSchedule.positive_rate_union
#print axioms Bgs.MeasureSchedule.coarsening_cost
