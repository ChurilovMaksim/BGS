import Std.Tactic

-- Characteristic polynomial of the scalar colligation block with s²=c.
theorem soft_block_char (c s x : Int) (h : s*s=c) :
    (x-(1-c))*x-s*s = (x-1)*(x+c) := by
  rw [h]
  grind

-- Norm loss of a soft complex occupation mark on the unit circle.
theorem soft_occupation_loss (c u v : Int) (h : u*u+v*v=1) :
    1-((1-c+c*u)*(1-c+c*u)+(c*v)*(c*v))
      = 2*(1-u)*c*(1-c) := by
  grind

-- Scalar Schur determinant clearing the denominator; bounded algebra only.
theorem determinant_factor (z c u w : Int) :
    (1-z*(1-c)*u)-w*z*c*u = 1-z*((1-c)+w*c)*u := by
  grind

-- Clearing denominators in the corrected Cayley identity.
theorem cayley_defect (z c u : Int) :
    (1-c)*(1-z*u)+c*(1+z*u) = 1-z*u+2*z*c*u := by
  grind

#print axioms soft_block_char
#print axioms soft_occupation_loss
#print axioms determinant_factor
#print axioms cayley_defect
