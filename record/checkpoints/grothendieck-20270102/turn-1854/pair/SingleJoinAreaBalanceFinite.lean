import Std.Tactic

-- Cross ratio times inverse amplitude, clearing the density denominator.
theorem corner_density_product (a b c d : Int) : (a*b)*(c*d)=(c*d)*(b*a) := by grind

-- Two-corner involution changes the difference to its negative.
theorem reverse_corner_difference (a b c d : Int) : a+b-c-d= -(c+d-a-b) := by grind

-- M independent third rootings times relative O(1/N) cancellation scaling.
theorem rooted_error_factor (m n e : Int) : (m+n)*e=m*e+n*e := by grind

#print axioms corner_density_product
#print axioms reverse_corner_difference
#print axioms rooted_error_factor
