import Std.Tactic

theorem upper_difference_positive_offsets (a b : Int) :
 (a+b)-(b-a)=2*a := by grind

theorem upper_difference_complement_offsets (a b n : Int) :
 ((n-a)+(n-b))-(b-a)=2*(n-b) := by grind

theorem lower_scale_separation_exact : (99*4*95 - 200*105 : Int)>0 := by decide

#print axioms upper_difference_positive_offsets
#print axioms upper_difference_complement_offsets
#print axioms lower_scale_separation_exact
