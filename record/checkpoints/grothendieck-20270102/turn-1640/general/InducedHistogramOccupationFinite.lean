import Std.Tactic

theorem kac_telescoping (a b c d : Int) : (a-b)+(b-c)+(c-d)=a-d := by omega

theorem return_clock_scale (r a n : Int) (h : r = a*n) (m k : Int) : (r*m)*k = a*(n*(m*k)) := by
  rw [h, Int.mul_assoc, Int.mul_assoc]

theorem occupation_binomial_partition (x y : Int) : (x+y)*(x+y)=x*x+(x*y+y*x)+y*y := by
  simp only [Int.add_mul, Int.mul_add]
  omega

theorem soft_woodbury_denominator (a b c z : Int) : (1-z*a)*(1-z*b)-z*z*c = 1-z*(a+b)+z*z*(a*b-c) := by
  simp only [Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_one, Int.mul_add, Int.mul_assoc]
  rw [← Int.mul_assoc a z b, Int.mul_comm a z, Int.mul_assoc z a b]
  omega

#print axioms kac_telescoping
#print axioms return_clock_scale
#print axioms occupation_binomial_partition
#print axioms soft_woodbury_denominator
