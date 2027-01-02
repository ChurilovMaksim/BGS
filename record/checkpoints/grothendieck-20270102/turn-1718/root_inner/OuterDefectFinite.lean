import Std.Tactic

-- Exact baseline subtraction in the first Cayley modulus defect, denominator cleared.
theorem outer_defect_baseline (h x y : Int) :
    2*h*x*(1+h*h*y*y)-2*h*x=2*h*h*h*x*y*y := by
  grind

-- Quadratic profile b=c(1-c) in logarithmic Taylor algebra.
theorem profile_taylor_second (c : Int) : c-c*c=c*(1-c) := by
  grind

-- Difference of squared moduli under a reciprocal real shift.
theorem cayley_real_defect (x y : Int) :
    (x+1)*(x+1)+y*y-((x-1)*(x-1)+y*y)=4*x := by
  grind

#print axioms outer_defect_baseline
#print axioms profile_taylor_second
#print axioms cayley_real_defect
