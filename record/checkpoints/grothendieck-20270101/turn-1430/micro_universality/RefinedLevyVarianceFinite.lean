import Std
/-! Bounded rational identities and nonnegative inequalities underlying the refined variance bound.
    No conditional Haar distribution, analytic field, cot residue or semigroup is formalized. -/
theorem inverse_good_cross (b x : Rat) (hb : b ≥ 1/2) (hx : x ≥ 0) :
    x ≤ (2*b)*x := by
  have hd : 2*b-1 ≥ 0 := by grind
  have hm := Rat.mul_nonneg hd hx
  grind

theorem bad_branch_square_markov (b : Rat) (hb : b ≤ 1/2) :
    4*(b-1)*(b-1) ≥ 1 := by
  have ha : 1-2*b ≥ 0 := by grind
  have hc : 3-2*b ≥ 0 := by grind
  have hm := Rat.mul_nonneg ha hc
  grind

theorem radial_integral_split (a x y : Rat) :
    a*x-a*y+3*(x*x-y*y)/2 =
    (a+3*(x+y)/2)*(x-y) := by grind

#print axioms inverse_good_cross
#print axioms bad_branch_square_markov
#print axioms radial_integral_split
