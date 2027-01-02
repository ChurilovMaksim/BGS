import Std.Tactic

-- Two labels, exact centering and row sums.
theorem centered_two_label_row (a b : Int) (h : a+b=2) :
  (a*a-2*a+1)+(a*b-a-b+1)=0 := by grind

-- Positive quadratic bound used in the gap-weighted Schur estimate.
theorem symmetric_product_bound (x y : Int) : 2*x*y ≤ x*x+y*y := by
  have h : 0 ≤ (x-y)*(x-y) := by
    by_cases h0 : 0 ≤ x-y
    · exact Int.mul_nonneg h0 h0
    · have h1 : x-y ≤ 0 := by omega
      exact Int.mul_nonneg_of_nonpos_of_nonpos h1 h1
  grind

-- A half-period odd clock's two signs' contrast.
theorem parity_cluster_contrast (x y : Int) :
  (x-y)^2=x*x-2*x*y+y*y := by grind

#print axioms centered_two_label_row
#print axioms symmetric_product_bound
#print axioms parity_cluster_contrast
