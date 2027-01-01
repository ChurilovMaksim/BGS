import Std
/-! Bounded algebraic constituents only, not bundle regularity, chart or W6 formalization. -/

theorem zygmund_product_second_difference
    (f0 fp fm g0 gp gm : Rat) :
    fp*gp + fm*gm - 2*f0*g0 =
      f0*(gp+gm-2*g0) + g0*(fp+fm-2*f0) +
      (fp-f0)*(gp-g0) + (fm-f0)*(gm-g0) := by grind

theorem half_period_second_difference (I Fp Fm : Rat)
    (hp : Fp = -I) (hm : Fm = -I) : Fp + Fm - 2*I = -4*I := by grind

theorem diameter_covariance (lam umin umax : Rat) :
    lam*(umax-umin) = lam*umax-lam*umin := by grind

theorem diameter_anchor_comparison (u v m : Rat)
    (hu : u ≤ 0) (hv : 0 ≤ v) (hm1 : v ≤ m) (hm2 : -u ≤ m)
    (hm3 : m = v ∨ m = -u) :
    m ≤ v-u ∧ v-u ≤ 2*m := by
  rcases hm3 with h | h <;> grind

theorem logarithmic_parameter_region (B a b : Rat)
    (hB : 1 < B) (ha : a = (B-1)/4) (hb : b = (B-1)/2) :
    0 < a ∧ a < b ∧ 1+a+b-B < 0 := by grind

theorem third_chain_composition_associative
    (f1 f2 f3 g1 g2 g3 h1 h2 h3 : Rat) :
    f3*(g1*h1)*(g1*h1)*(g1*h1) +
      3*f2*(g1*h1)*(g2*h1*h1+g1*h2) +
      f1*(g3*h1*h1*h1+3*g2*h1*h2+g1*h3) =
    (f3*g1*g1*g1+3*f2*g1*g2+f1*g3)*h1*h1*h1 +
      3*(f2*g1*g1+f1*g2)*h1*h2+(f1*g1)*h3 := by grind

#print axioms zygmund_product_second_difference
#print axioms half_period_second_difference
#print axioms diameter_covariance
#print axioms diameter_anchor_comparison
#print axioms logarithmic_parameter_region
#print axioms third_chain_composition_associative
