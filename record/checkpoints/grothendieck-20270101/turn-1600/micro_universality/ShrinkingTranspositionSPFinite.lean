import Std
/-! Finite real/Rat algebra only, not full physical W6 or asymptotic gamma estimates. -/
theorem even_transposition_square_nonnegative (u v : Rat) :
  0 ≤ (u*u-v*v)*(u*u-v*v) := by
  rcases (Rat.le_total : (0 : Rat) ≤ u*u-v*v ∨ u*u-v*v ≤ 0) with h | h
  · exact Rat.mul_nonneg h h
  · have hneg : 0 ≤ -(u*u-v*v) := by grind
    have hh := Rat.mul_nonneg hneg hneg
    grind

theorem cutoff_binomial_ratio_example :
  (3:Rat)/8*56=21 := by grind

theorem same_clock_monotone_product (a b c d : Rat)
    (ha : 0 ≤ a) (hab : a ≤ b) (hc : 0 ≤ c) (hcd : c ≤ d) :
  a*c ≤ b*d := by
  have hb : 0 ≤ b := Rat.le_trans ha hab
  exact Rat.le_trans (Rat.mul_le_mul_of_nonneg_right hab hc) (Rat.mul_le_mul_of_nonneg_left hcd hb)

theorem exact_constant_light_difference (a b c : Rat) :
  a*(1+b)+c-a=a*b+c := by grind

theorem square_root_scale_proxy (n m : Rat) (hn : n ≠ 0) :
  (n*(m/n)*(m/n))*n=m*m := by grind

#print axioms even_transposition_square_nonnegative
#print axioms cutoff_binomial_ratio_example
#print axioms same_clock_monotone_product
#print axioms exact_constant_light_difference
#print axioms square_root_scale_proxy
