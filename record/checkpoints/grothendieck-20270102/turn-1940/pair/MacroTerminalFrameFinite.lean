import Std.Tactic
theorem local_midpoint_phase (a b c : Int) :
  a+b+c-(a+b)=c := by grind
theorem mixed_Jacobian_cancel_clear (a b c : Int) :
  (a*b)*c=a*(b*c) := by grind
theorem shifted_momentum_difference (x k l : Int) :
  x+(k+l)-k=x+l := by grind
#print axioms local_midpoint_phase
#print axioms mixed_Jacobian_cancel_clear
#print axioms shifted_momentum_difference
