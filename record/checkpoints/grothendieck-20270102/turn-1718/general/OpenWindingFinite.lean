import Std.Tactic

theorem clock_shift_index (m n k : Int) : (m+n)-k = (m-k)+n := by omega

theorem centered_second_moment_atom (n m c : Int) (h : m*(1-c)=n) :
  (m-n)*(m-n)*(1-c)+n*n*c = m*n-n*n := by
  have h1 : n = m-m*c := by simpa [Int.mul_sub, Int.mul_one] using h.symm
  rw [h1]
  simp only [Int.sub_mul, Int.mul_sub, Int.mul_one, Int.mul_assoc]
  have h2 : m*(m*c)=m*(c*m) := by ac_rfl
  have h3 : m*(c*(m*c))=m*(m*(c*c)) := by ac_rfl
  omega

theorem projection_cross_scalar (a b : Int) (hp : a*a+b=a) : b=a-a*a := by omega

theorem radial_log_deficit (x s : Int) (h : x≤s) : s-x≥0 := by omega

#print axioms clock_shift_index
#print axioms centered_second_moment_atom
#print axioms projection_cross_scalar
#print axioms radial_log_deficit
