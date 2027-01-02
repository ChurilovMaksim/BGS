import Std.Tactic

-- Two-element Cauchy identity for a geometric orbit group.
theorem orbit_two_variance (x y : Int) :
    2*(x*x+y*y)-(x+y)*(x+y)=(x-y)*(x-y) := by
  grind

-- Trace-minus-one-eigenmode lower budget at the exact leading scales.
theorem extensive_mass_budget (n m : Int) : (n+m)-m=n := by omega

-- Same geometric diagonal counted once with root multiplicity d.
theorem group_multiplicity (d b : Int) : d*(d*b*b)=(d*b)*(d*b) := by
  grind

#print axioms orbit_two_variance
#print axioms extensive_mass_budget
#print axioms group_multiplicity
