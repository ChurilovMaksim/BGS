import Std.Tactic

-- Two-point discrete convolution mass identity, without normalization.
theorem convolution_mass_two (g h : Int) :
  g*g+h*h+(g*h+h*g)=(g+h)^2 := by grind

-- Both centerings and exact average scalar cancel the cross terms.
theorem centered_cross_two (a c d x : Int) (h : c+d=2*a) :
  (c-a)*x+(d-a)*x = 0 := by grind

-- Three error terms for two simultaneous root-field replacements.
theorem two_shore_error_expand (q p d e x : Int) :
  (q+d)*x*(p+e)*x-q*x*p*x=d*x*p*x+q*x*e*x+d*x*e*x := by grind

#print axioms convolution_mass_two
#print axioms centered_cross_two
#print axioms two_shore_error_expand
