import Std.Tactic

-- Exact affine comparator, real and imaginary integer-coordinate parts.
theorem hard_soft_real_part (p t c : Int) :
  (1-p+p*t*c)-(1-p+p*t)*c=(1-p)*(1-c) := by grind

theorem hard_soft_imag_part (p t c : Int) :
  p*t*c-(p*t)*c=0 := by grind

-- The exact scalar defect decomposition after squaring.
theorem loss_margin (p c : Int) :
  1-(1-p*(1-c))*(1-p*(1-c))-p*(1-c)
  =p*(1-c)*(1-p*(1-c)) := by grind

#print axioms hard_soft_real_part
#print axioms hard_soft_imag_part
#print axioms loss_margin
