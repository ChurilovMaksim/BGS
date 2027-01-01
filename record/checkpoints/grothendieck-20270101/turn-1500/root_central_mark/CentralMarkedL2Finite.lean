import Std

/-! Scoped finite algebra only; no claim that the analytic Parseval or operator
comparison is formalized here. -/

theorem two_singular_values_square (x y : Rat) :
  2 * (x*x + y*y) - (x+y)*(x+y) = (x-y)*(x-y) := by grind

theorem two_geometric_partial_sum (r : Rat) :
  (1-r)*(1+r+r^2+r^3) = 1-r^4 := by grind

theorem first_unrestricted_mark_rational (z q : Rat) :
  1-z*(1+q) = (1-z)-z*q := by grind

theorem quadratic_transfer_expansion (x y h : Rat) :
  (x*x-y*y)*h = (x-y)*(2*y+(x-y))*h := by grind

#print axioms two_singular_values_square
#print axioms two_geometric_partial_sum
#print axioms first_unrestricted_mark_rational
#print axioms quadratic_transfer_expansion
