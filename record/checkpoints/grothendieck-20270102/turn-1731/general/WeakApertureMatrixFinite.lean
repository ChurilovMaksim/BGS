import Std.Tactic

/-- Two loss differences give the common mixed finite coefficient. -/
theorem mixed_second_difference (x y z l m c : Int)
    (h₁ : x-y=c*l) (h₂ : y-z=c*m) :
    x-2*y+z=c*(l-m) := by
  rw [Int.mul_sub]
  omega

/-- Exact defect resolvent numerator after clearing the nonzero scalar radius. -/
theorem defect_radial_numerator (q a b : Int) :
    q*(a-b)+(1-q)*a = a-q*b := by
  simp only [Int.mul_sub, Int.sub_mul, Int.one_mul]
  omega

/-- Laplace second-difference prefactor. -/
theorem mixed_geometric_prefactor (q : Int) :
    q*q-2*q+1=(q-1)*(q-1) := by
  simp only [Int.mul_sub, Int.sub_mul, Int.mul_one, Int.one_mul]
  omega

/-- One complete block plus the remaining aperture loss. -/
theorem weighted_loss (n p c : Int) (h : n≥c*p) : n-c*p≥0 := by omega

#print axioms mixed_second_difference
#print axioms defect_radial_numerator
#print axioms mixed_geometric_prefactor
#print axioms weighted_loss
