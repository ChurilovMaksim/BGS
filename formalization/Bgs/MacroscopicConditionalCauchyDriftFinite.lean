import Lean

/-! Exact finite algebra for the two-fold disk Herglotz identity and
microscopic lift index normalization, plus scalar intensity loss/saturation.
No analytic boundary theorem, ergodicity, or limiting probability is formalized. -/
namespace MacroscopicConditionalCauchyDriftFinite

theorem dyadic_fold_numerator (a w : Rat) :
    (a+w)*(a+w)+(a-w)*(a-w) = 2*(a*a+w*w) := by
  grind

theorem dyadic_fold_denominator (a w : Rat) :
    (a-w)*(a+w) = a*a-w*w := by
  grind

theorem lift_turn_index (K L k : Int) :
    K*L*k = (K*k)*L := by
  grind

theorem lift_turn_signed_index (K L k q s : Int) :
    L*(K*k+q-K*s) = L*(q-K*s)+K*k*L := by
  grind

theorem lossless_width (f rho w : Rat)
    (h : w=f-rho) (hs : rho=f) : w=0 := by
  grind

theorem nonnegative_width_bound (f rho w : Rat)
    (h : w=f-rho) (hw : 0≤w) : rho≤f := by
  grind

#print axioms dyadic_fold_numerator
#print axioms dyadic_fold_denominator
#print axioms lift_turn_index
#print axioms lift_turn_signed_index
#print axioms lossless_width
#print axioms nonnegative_width_bound

end MacroscopicConditionalCauchyDriftFinite
