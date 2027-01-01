import Std

/-! Bounded rational algebra for the tilted Beta graph-norm core proof.
    Integrability, complex annulus, analyticity, semigroup and weak-law
    conclusions are NOT formalized in these finite kernels. -/

theorem beta_side_product_amgm (b c : Rat) :
  (1-(b+c)/2)^2-(1-b)*(1-c)=(b-c)^2/4 := by grind

theorem beta_perturbation_split (a s e n p : Rat) :
  a+s*p-e*(s+n)*p = (a+(1-e)*s*p)-e*n*p := by grind

theorem graph_approximation_three_errors (jK jA jLK jLA : Rat) :
  jK-jA=(jLK-jLA)+(jK-jLK)-(jA-jLA) := by grind

theorem shared_phase_quadratic_cancellation (x : Rat) :
  ((1+x)^2-1)+((1-x)^2-1)=2*x*x := by grind

theorem cauchy_cot_scale_cross (l h : Rat) (hl : l ≠ 0) :
  (h/l)*l=h := by grind

theorem bounded_pair_mixture_convex_pin (z1 z0 p : Rat)
    (hp : p>0) (hz : z0>z1) : p*z0+(1-p)*z1>z1 := by
  have hm : p*(z0-z1)>0 := by
    have hdiff : z0-z1>0 := by grind
    exact Rat.mul_pos hp hdiff
  grind

#print axioms beta_side_product_amgm
#print axioms beta_perturbation_split
#print axioms graph_approximation_three_errors
#print axioms shared_phase_quadratic_cancellation
#print axioms cauchy_cot_scale_cross
#print axioms bounded_pair_mixture_convex_pin
