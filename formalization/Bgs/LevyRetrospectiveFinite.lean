import Std
/-! Bounded rational algebra for central-split retrospection.
    No measure, Markov semigroup or ergodic theorem is formalized here. -/
theorem atom_zero_mixture (p a b : Rat) (hp : p > 0) (h1 : p ≤ 1) (ha : a ≥ 0) (hb : b ≥ 0)
    (hz : p*a+(1-p)*b=0) : a = 0 := by
  have hn : (1-p)*b ≥ 0 := by
    have hc : 1-p ≥ 0 := by grind
    exact Rat.mul_nonneg hc hb
  by_cases hnz : a = 0
  · exact hnz
  · have hpa : p*a>0 := by
      have hap : a>0 := by grind
      exact Rat.mul_pos hp hap
    grind

theorem atom_mixture_difference (p a b c : Rat) :
    p*a+(1-p)*b-c=p*(a-c)+(1-p)*(b-c) := by grind

theorem two_tail_errors (j l z : Rat) :
    z-l=(j-l)-(j-z) := by grind

#print axioms atom_zero_mixture
#print axioms atom_mixture_difference
#print axioms two_tail_errors
