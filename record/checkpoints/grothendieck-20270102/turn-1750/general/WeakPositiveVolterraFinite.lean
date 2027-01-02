import Std.Tactic

/-- Scalar two-date chronological remainder. -/
theorem two_date_product (x y : Int) :
    (1+x)*(1+y)-1-x-y=x*y := by
  simp only [Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one]
  omega

/-- Scalar accretive Gram split. -/
theorem accretivity_scalar (g d l : Int) (h : 2*l=g-d) (hg : g≥0) (hd : d≤1) :
    2*(1+l)≥1 := by omega

/-- Scalar high-cut comparison. -/
theorem high_cut_bound (s a : Int) (h : s≥2*a) : s≤2*(s-a) := by omega

#print axioms two_date_product
#print axioms accretivity_scalar
#print axioms high_cut_bound
