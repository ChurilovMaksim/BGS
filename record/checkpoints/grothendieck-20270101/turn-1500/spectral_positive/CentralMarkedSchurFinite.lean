import Std

/-! Scoped finite algebra for the fixed-vacuum Schur bridge.  The analytic Taylor,
Fredholm, native operator and physical color statements are proved in the mathematical text. -/

theorem scalar_fixed_vacuum_schur (z a b c d : Rat) :
  (1-z*a)*(1-z*d)-z^2*b*c = (1-z*d)-z*(a*(1-z*d)+z*b*c) := by grind

theorem degree_four_excursion (x b c : Rat) : (x*b)*(x^3*c)=x^4*(b*c) := by grind

theorem mark_defect_decomposition (b p q : Rat) (h : p+q=1) : b-1 = p*(b-1)+q*(b-1) := by grind

theorem two_color_constant (a b t s : Rat) : (1-a-b)+t*a+s*b=1+(t-1)*a+(s-1)*b := by grind

#print axioms scalar_fixed_vacuum_schur
#print axioms degree_four_excursion
#print axioms mark_defect_decomposition
#print axioms two_color_constant
