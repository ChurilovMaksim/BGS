import Std.Tactic

theorem pair_odd_antisym (g h x : Int) :
 g*x+h*(-x)=(g-h)*x := by grind

theorem odd_two_point_total (x : Int) : x+(-x)=0 := by omega
#print axioms pair_odd_antisym
#print axioms odd_two_point_total
