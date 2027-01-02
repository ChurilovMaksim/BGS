import Std.Tactic
theorem frame_phase_kernel_imag (a b c d p : Int) :
  ((b*c-a*d)*p)=b*c*p-a*d*p := by grind
theorem frame_nonreal_positive (v p : Int) (hv : v ≠ 0) (hp : 0 < p) :
  v*p ≠ 0 := by
  intro h; exact hv ((Int.mul_eq_zero.mp h).resolve_right (by omega))
#print axioms frame_phase_kernel_imag
#print axioms frame_nonreal_positive
