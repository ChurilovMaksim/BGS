import Std

/-! Scoped exact rational/algebra checks for the full W6 tagged triangle.
Not formalization of orbit geometry, analytic resummation, or BGS. -/

theorem combined_rectangle_constant : (1:Rat)/2 + 1/2 = 1 := by grind

theorem finite_light_degree_two (t ell : Rat) :
    (t^2/2-t/4) + (t^2/2-9*t/4+2) -(t-1/2)/2-ell/4 =
      (t-3/2)^2-ell/4 := by grind

theorem finite_light_parity_weight (ell : Rat) :
    1/60 - ell/4 * (8/3) = 1/60 - 2*ell/3 := by grind

theorem odd_five_tag_plus (u v z : Rat) :
    z/5*(u^5-(-v)^5) = z/5*(u^5+v^5) := by grind

theorem coarse_fifth_sign (p : Rat) :
    p^5/5 - 2*p^5/5 = -p^5/5 := by grind

theorem quadratic_exclusion_restored (s ell : Rat) :
    -8/3 - s*(1/60-2*ell/3) + s*(1/60-2*ell/3) = -8/3 := by grind

#print axioms combined_rectangle_constant
#print axioms finite_light_degree_two
#print axioms finite_light_parity_weight
#print axioms odd_five_tag_plus
#print axioms coarse_fifth_sign
#print axioms quadratic_exclusion_restored
