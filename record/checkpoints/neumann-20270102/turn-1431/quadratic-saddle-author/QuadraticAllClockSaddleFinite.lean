import Std
namespace BGS.QuadraticAllClockSaddleFinite
/-- Scaled scalar normal-form cancellation, independent of invertibility convention. -/
theorem contracted_cubic_correction (u b q t : Int) (h : 6*b*q=t*u*u) :
 6*(u*b*q)=t*u*u*u := by
 have hp:=congrArg (fun x:Int => x*u) h
 grind
theorem wrong_sign_doubles_cubic (u b q t : Int) (h : 6*b*q=t*u*u) :
 6*(u*b*q)+t*u*u*u=2*t*u*u*u := by
 have h0:=contracted_cubic_correction u b q t h;grind
/-- Two-coordinate version permits a genuinely nondiagonal Hessian and nonseparable cubic. -/
theorem contracted_mixed_tensor (a b c u v q r tx ty : Int)
 (hx : 6*(a*q+b*r)=tx) (hy : 6*(b*q+c*r)=ty) :
 6*(u*(a*q+b*r)+v*(b*q+c*r))=u*tx+v*ty := by grind

def det2 (a b c d : Int) := a*d-b*c
theorem transition_is_one_rank (a b c d x y s t : Int) :
 det2 (a+x*s) (b+x*t) (c+y*s) (d+y*t)=
   det2 a b c d+s*(d*x-b*y)+t*(a*y-c*x) := by
 simp only [det2];grind

def tr2 (a b c d : Int) := a*a+2*b*c+d*d
theorem no_hermitian_assumption_trace_square (a b c d : Int) :
 tr2 a b c d= a*a+b*c+c*b+d*d := by simp only [tr2];grind
theorem off_diagonal_hs_bound (b c : Int) : 2*b*c≤b*b+c*c := by
 by_cases h : b≤c
 · have hs : 0≤(c-b)*(c-b) := Int.mul_nonneg (by omega) (by omega);grind
 · have hs : 0≤(b-c)*(b-c) := Int.mul_nonneg (by omega) (by omega);grind

/-- OU interpolation leaves precisely these mixed derivative terms; variances are arbitrary. -/
theorem ou_diagonal_minus_full (p v w c a b : Int) :
 (p-1)*v*a*a+(p-1)*w*b*b-2*c*a*b=
 p*(v*a*a+w*b*b)-(v*a*a+2*c*a*b+w*b*b) := by grind
theorem p_one_fails_positive_correlation : (0:Int)*4+0*4-2*1*1*1<0 := by decide
theorem correlated_two_matrix_guard (x y : Int) : 2*x*x+2*y*y-2*x*y≥0 := by
 have hp:=off_diagonal_hs_bound x y
 have hx : 0≤x*x := by by_cases h:0≤x;exact Int.mul_nonneg h h;have hz:0≤(-x)*(-x):=Int.mul_nonneg (by omega) (by omega);grind
 have hy : 0≤y*y := by by_cases h:0≤y;exact Int.mul_nonneg h h;have hz:0≤(-y)*(-y):=Int.mul_nonneg (by omega) (by omega);grind
 have hxx : 2*x*x=2*(x*x) := by grind
 have hyy : 2*y*y=2*(y*y) := by grind
 omega

def square (z : Int×Int) := (z.1*z.1-z.2*z.2,2*z.1*z.2)
theorem rotated_real_linear_covariance_is_imaginary (x : Int) : square (x,-x)=(0,-2*x*x) := by
 simp only [square];grind
theorem rotated_quartic_is_real (x : Int) : square (square (x,-x))=(-4*x^4,0) := by
 simp only [square];grind
theorem normalized_local_first_error_extensive (d m n : Nat) (h : d≤m) :
 d*n≤m*n := Nat.mul_le_mul_right n h
theorem linear_phase_branch_on_fixed_times (x n : Int) : x*n+n*(-x)=0 := by grind
theorem mean_not_sum_abs (x : Int) : x+(-x)=0 := by omega
#print axioms contracted_cubic_correction
#print axioms wrong_sign_doubles_cubic
#print axioms contracted_mixed_tensor
#print axioms transition_is_one_rank
#print axioms no_hermitian_assumption_trace_square
#print axioms off_diagonal_hs_bound
#print axioms ou_diagonal_minus_full
#print axioms p_one_fails_positive_correlation
#print axioms correlated_two_matrix_guard
#print axioms rotated_real_linear_covariance_is_imaginary
#print axioms rotated_quartic_is_real
#print axioms normalized_local_first_error_extensive
#print axioms linear_phase_branch_on_fixed_times
#print axioms mean_not_sum_abs
end BGS.QuadraticAllClockSaddleFinite
