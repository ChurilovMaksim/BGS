import Lean

-- Finite/algebraic guards only; no native FIO or projection norm theorem formalized.
theorem sign_squared_flux (m n a b : Int) (hm : m*m=1) : (m*a)*(m*n*b)=n*a*b := by grind

theorem bare_balanced_flux (a b : Int) : a*b-a*b+a*b-a*b=0 := by omega

theorem noncoincident_maxima_example : (5:Nat)>3 ∧ (5:Nat)>4 ∧
  (5*2-1*5+3*4-1 : Int) ≠ 0 := by decide

theorem strict_margin_guard (b r d : Int) (hb : 0 ≤ b) (hyp : 4*b < d*r) : b*2 < d*r := by omega

theorem quarter_projection_loss : (7:Nat)<8 := by decide

#print axioms sign_squared_flux
#print axioms bare_balanced_flux
#print axioms noncoincident_maxima_example
#print axioms strict_margin_guard
#print axioms quarter_projection_loss
