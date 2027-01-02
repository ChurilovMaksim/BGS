import Std.Tactic

/-- Scalar counterpart of the two-factor trace cutoff telescoping. -/
theorem cutoff_trace_split (a c : Int) :
    a-c*a*c=(1-c)*a+c*a*(1-c) := by
  simp only [Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_one]
  omega

/-- A rank-one removal bounded by top comparator mass is negligible on the first scale. -/
theorem first_mass_interval (t op neg : Int)
    (h₁ : neg≤t) (h₂ : t-op≤neg) :
    0≤t-neg ∧ t-neg≤op := by omega

/-- Bare matrix-iterate denominator after clearing the factor 2. -/
theorem bare_frobenius_denominator (a b : Int) (h : a*a=1+b*b) :
    4*a*a+5*b*b+4=8+9*b*b := by
  simp only [Int.mul_assoc]
  rw [h,Int.mul_add,Int.mul_one]
  omega

#print axioms cutoff_trace_split
#print axioms first_mass_interval
#print axioms bare_frobenius_denominator
