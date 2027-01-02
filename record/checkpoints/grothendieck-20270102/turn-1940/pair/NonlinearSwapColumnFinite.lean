import Std.Tactic
theorem midpoint_constraint (m1 m2 v1 v2 : Int)
    (h : 2*(m1-m2)=v2-v1) : 2*m1+v1=2*m2+v2 := by omega
theorem total_chord_swap (y1 y2 z1 z2 : Int) :
  (z2-y1)+(z1-y2)=(z1-y1)+(z2-y2) := by grind
theorem mixed_two_dim_det (a b c d : Int) :
  (a+c)*(b+d)-(a+d)*(b+c)=(a-b)*(d-c) := by grind
#print axioms midpoint_constraint
#print axioms total_chord_swap
#print axioms mixed_two_dim_det
