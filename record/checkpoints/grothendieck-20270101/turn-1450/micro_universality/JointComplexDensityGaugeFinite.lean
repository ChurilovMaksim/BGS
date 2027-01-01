import Std
/-! Bounded rational identities for the two real components of the complex mean-square difference.
    No complex analysis or stochastic flow formalized. -/
theorem complex_two_component_square (a b c d : Rat) :
    (a-c)^2+(b-d)^2 = a*a+b*b+c*c+d*d-2*(a*c+b*d) := by grind

theorem equal_variance_sum (a b : Rat) (h : a=b) :
    a+b=2*a := by grind

theorem two_tag_differences (a b c d : Rat) :
    (a-c)+(c-d)+(d-b)=a-b := by grind

#print axioms complex_two_component_square
#print axioms equal_variance_sum
#print axioms two_tag_differences
