import Std.Tactic

-- Scalar Cayley numerator/denominator after clearing the denominator.
theorem fractional_cayley_num (u s : Int) :
    (1+u)*(1-s)-(1-u)*(1+s)=2*(u-s) := by
  grind

theorem fractional_cayley_den (u s : Int) :
    (1+u)*(1-s)+(1-u)*(1+s)=2*(1-u*s) := by
  grind

-- Norm squares differ only by a real-part term.
theorem cayley_modulus_loss (h x y : Int) :
    (1+h*x)*(1+h*x)+h*h*y*y-((1-h*x)*(1-h*x)+h*h*y*y)=4*h*x := by
  grind

-- Soft reciprocal product exact after clearing w denominator.
theorem reciprocal_soft_product (w c : Int) :
    (w*(1-c)+c)*((1-c)+w*c)
    = w+(w*w+1-2*w)*c*(1-c) := by
  grind

#print axioms fractional_cayley_num
#print axioms fractional_cayley_den
#print axioms cayley_modulus_loss
#print axioms reciprocal_soft_product
