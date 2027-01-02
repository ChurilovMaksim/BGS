import Std.Tactic
theorem jacobian_ratio_clear (a p wx wz wy wzy : Int) :
  (a*p*wx*wzy)*(wy*wz)=(a*p*wy*wzy)*(wx*wz) := by grind
theorem area_angle_telescope_two (a b c d : Int) :
  (a*b)*(c*d)=(a*c)*(b*d) := by grind
theorem midpoint_shift_cancel (x v : Int) : (2*x+v)-v=2*x := by grind
#print axioms jacobian_ratio_clear
#print axioms area_angle_telescope_two
#print axioms midpoint_shift_cancel
