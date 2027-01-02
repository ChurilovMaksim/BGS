import Std.Tactic

-- Finite centered product-log addition identity (two factors and two slots).
theorem centered_log_product (x y u v : Int) :
  2*(x+u)-(x+y+u+v)
    = (2*x-(x+y))+(2*u-(u+v)) := by grind

-- Exact determinant-centered cancellation of linear terms.
theorem determinant_linear_cancel (x y c d : Int) (h : x+y=2*c) :
  d*(x-c)+d*(y-c)=0 := by grind

-- Elementary quadratic split controlling complete/incomplete block norm.
theorem quadratic_block_split (x y : Int) :
  (x+y)^2 ≤ 2*x*x+2*y*y := by
  have h : 0 ≤ (x-y)*(x-y) := by
    by_cases h0 : 0 ≤ x-y
    · exact Int.mul_nonneg h0 h0
    · have h1 : x-y ≤ 0 := by omega
      exact Int.mul_nonneg_of_nonpos_of_nonpos h1 h1
  grind

#print axioms centered_log_product
#print axioms determinant_linear_cancel
#print axioms quadratic_block_split
