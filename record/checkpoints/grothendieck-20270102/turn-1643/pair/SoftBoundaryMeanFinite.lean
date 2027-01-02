import Std.Tactic

-- Denominator-cleared real Cayley baseline subtraction.
theorem cayley_baseline (t x y : Int) :
  (2*((t+x)*(t+x)+y*y)-2*t*(t+x))*(t+x)
    - 2*x*((t+x)*(t+x)+y*y)=2*t*y*y := by grind

-- Scalar occupation loss identity in real coordinates w=u+i v.
theorem occupation_loss (g u v : Int) :
  1-(1-g+u*g)*(1-g+u*g)-(v*g)*(v*g)
    = (1-u*u-v*v)*g+((1-u)*(1-u)+v*v)*g*(1-g) := by grind

#print axioms cayley_baseline
#print axioms occupation_loss
