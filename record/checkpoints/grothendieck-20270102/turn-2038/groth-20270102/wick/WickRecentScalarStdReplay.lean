import Std
/-! Fresh rational scalar companion replay, not the unchanged Mathlib/Real source modules,
    and not a formalization of native dynamics or matrix spectral estimates. -/
theorem loss_imaginary_sign (ar ai pr pi : Rat) :
  2 * (ai * pr - ar * pi) = 2 * (ai * pr + (-ar) * pi) := by grind
theorem loss_self_cycle_subtract (m n a b p : Rat) :
  2*m*(2*(a+b*p)/n^2 - 2*b*p/n^2) = 4*m*a/n^2 := by grind
theorem loss_clock_normalization (m n c : Rat) (hn : n ≠ 0) (hm : m ≠ 0) :
  (1/n^2)*(n/m)*(4*m/n^2*c)/4 = c/n^3 := by grind
theorem loss_four_phase (a b x y : Rat) :
  (a+b+x+y)+(a+b-x-y)+(a+b+x-y)+(a+b-x+y) = 4*(a+b) := by grind
theorem dual_quadratic_contrast (a b c : Rat) :
  (a+b+c)^2 + (a+b-c)^2 - 2*(a+b)^2 = 2*c^2 := by grind
theorem dual_midpoint (x y v : Rat) : ((x+v)+x-y-(y+v))/2=x-y := by grind
theorem dual_reciprocal (a b c : Rat) (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0) :
  (a*b/c)*(c/(a*b))=1 := by grind
theorem dual_diag_subtract (m n a b : Rat) :
  2*m*(2*a/n^2+2*b/n^2)-4*m*b/n^2=4*m*a/n^2 := by grind
theorem gap_split_shift (A a b c d : Rat) :
  2*A-(A-a+c)-(A-b+d)=a+b-c-d := by grind
theorem gap_split_endpoint (p q n : Rat) : 2*p*q-(n*p+n*p)=2*p*q-2*n*p := by grind
theorem gap_delay_sym (A B C : Rat) : ((A+B+C)+(A-B+C))/2=A+C := by grind
theorem tent_tail_exact (x : Rat) :
  256*((x-5/4)^2-(x-7/4)^2-(x-3/2))=0 := by grind
theorem tent_regular_second_difference (s h : Rat) :
  256*((s-h)^2+(s+h)^2)/2-256*s^2=256*h^2 := by grind
theorem tent_weight_moment_subtract (a b c d e k : Rat) :
  (a+b+c+d+e)*k-a*k-b*k-c*k-d*k-e*k=0 := by grind
#print axioms loss_imaginary_sign
#print axioms loss_self_cycle_subtract
#print axioms loss_clock_normalization
#print axioms loss_four_phase
#print axioms dual_quadratic_contrast
#print axioms dual_midpoint
#print axioms dual_reciprocal
#print axioms dual_diag_subtract
#print axioms gap_split_shift
#print axioms gap_split_endpoint
#print axioms gap_delay_sym
#print axioms tent_tail_exact
#print axioms tent_regular_second_difference
#print axioms tent_weight_moment_subtract
