import Std.Tactic
theorem stable_gap_sublevel_integer (s t f g e : Int)
    (h : 2*(g-f) ≤ t-s)
    (hl : -e ≤ g-t) (hr : f-s ≤ e) :
    t-s ≤ 4*e := by omega
theorem close_count_partition (m mp d0 l : Int) (h : d0 ≤ mp-m) (h2 : mp-m < l) :
    m+d0 ≤ mp ∧ mp < m+l := by omega
theorem medium_area_derivative (a b c : Int) :
  -(b-a)+(c-a)=c-b := by grind
#print axioms stable_gap_sublevel_integer
#print axioms close_count_partition
#print axioms medium_area_derivative
