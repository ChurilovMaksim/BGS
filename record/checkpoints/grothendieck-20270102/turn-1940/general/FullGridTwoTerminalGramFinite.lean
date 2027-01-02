import Std.Tactic

/-- Finite cyclic row summation by parts, additive scalar identity. -/
theorem row_three_terms (a b c d u v w : Int) :
  u*(b-a)+v*(c-b)+w*(d-c) = w*d-u*a+(u-v)*b+(v-w)*c := by
  simp only [Int.mul_sub, Int.sub_mul]
  omega

/-- Subtracting the rooted diagonal and its nonidentical geometric reroots
    gives exactly the distinct-geometric subtotal. -/
theorem distinct_geometric_subtraction (all diag same other : Int)
    (h : all=diag+same+other) : other=all-diag-same := by omega

/-- Full-grid two-label normalization is the square of the one-grid size. -/
theorem grid_dimension (n : Int) : (n*n)*(n*n)=n*n*n*n := by
  rw [Int.mul_assoc (n*n) n n]

#print axioms row_three_terms
#print axioms distinct_geometric_subtraction
#print axioms grid_dimension
