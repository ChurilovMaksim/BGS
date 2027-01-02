import Std.Tactic

-- Division-free scalar complex damping identity for integer polynomial
-- symbols; the analytic inequality uses 0<=c<=1 and 0<p<1.
theorem weak_complex_loss (p c t : Int) :
  (2*p*(1-c*t)-p*p*(1-2*c*t+c*c))-p*(1-p)*(1-2*c*t+c*c)=p*(1-c*c) := by grind

-- The exact identity underlying the sectorial contraction inequality.
theorem sectorial_scalar (c t : Int) :
  2*(1-c*t)-(1-2*c*t+c*c)=1-c*c := by grind

#print axioms weak_complex_loss
#print axioms sectorial_scalar
