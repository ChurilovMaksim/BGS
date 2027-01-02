import Std

/-! Bounded rational identities used in the variable-label paired hook transform.
This is not a formalization of hook irreducibility, permutation class orthogonality,
the full exterior determinant theorem, or the physical orbit approximation. -/

theorem one_shore_sign_flip_cancels (a b w : Rat) :
    a * b * w + (-a) * b * w = 0 := by grind

theorem two_shore_sign_flip_preserves (a b w : Rat) :
    (-a) * (-b) * w = a * b * w := by grind

theorem hook_four_term_expansion (a b c d x y : Rat) :
    (a - x*b) * (c - y*d) =
    a*c - y*a*d - x*b*c + x*y*b*d := by grind

theorem exterior_first_derivative_slot (shared mean : Rat) :
    shared - (shared + mean) = -mean := by grind

theorem mixed_derivative_exact_sign (mean h : Rat) :
    (-mean)*(-mean)*h = mean^2*h := by grind

theorem bordered_minor_schur_numerator (a b c e : Rat) :
    a*c-b*e = c*a-e*b := by grind

theorem constant_label_hook_factor (x y a b : Rat) :
    (a-x*a)*(b-y*b) = (1-x)*(1-y)*a*b := by grind

#print axioms one_shore_sign_flip_cancels
#print axioms two_shore_sign_flip_preserves
#print axioms hook_four_term_expansion
#print axioms exterior_first_derivative_slot
#print axioms mixed_derivative_exact_sign
#print axioms bordered_minor_schur_numerator
#print axioms constant_label_hook_factor
