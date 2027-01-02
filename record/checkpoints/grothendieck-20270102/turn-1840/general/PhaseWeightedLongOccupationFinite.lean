import Std.Tactic

/-- Two-return weights telescope under one positive recurrence. -/
theorem weighted_piece_recurrence (mass old delta lam c : Int)
    (hm : mass≤old) (hd : delta≥0) (hc : c≥0) :
    c*(delta*mass+lam*old)≤c*(delta+lam)*old := by
  have hh : delta*mass≤delta*old := Int.mul_le_mul_of_nonneg_left hm hd
  rw [Int.mul_assoc c (delta+lam) old]
  apply Int.mul_le_mul_of_nonneg_left _ hc
  rw [Int.add_mul]
  omega

/-- Three-step finite triangular averaging drift numerator. -/
theorem memory_drift_three (a b c d : Int) :
    (3*b+2*c+d)-(3*a+2*b+c)=-3*a+b+c+d := by omega

/-- Product telescoping error in a finite ordered block, scalar core. -/
theorem product_split (a b c d : Int) :
    a*b-c*d=(a-c)*b+c*(b-d) := by
  simp only [Int.sub_mul, Int.mul_sub]
  omega

#print axioms weighted_piece_recurrence
#print axioms memory_drift_three
#print axioms product_split
