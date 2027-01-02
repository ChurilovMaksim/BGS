import Std.Tactic

-- Clearing denominators, the upper disk endpoint is the clock deficit.
theorem clock_deficit_numerator (r s : Int) :
  (1-r*s)^2-(r*r-2*r*s+s*s)*(1-r*s)
    =(r*s*(1-r*s)+(1-r*r)*(1-s*s))*(1-r*s) := by
  -- This identity as written uses the denominator twice; normalize:
  grind

-- Scalar real-part numerator of the Möbius extremizer deficit.
theorem mobius_real_deficit (c x y : Int) :
  (1-x)*(1-c*x)+c*y*y
    =(1-c)*(1-x)+c*((1-x)^2+y*y) := by grind

#print axioms clock_deficit_numerator
#print axioms mobius_real_deficit
