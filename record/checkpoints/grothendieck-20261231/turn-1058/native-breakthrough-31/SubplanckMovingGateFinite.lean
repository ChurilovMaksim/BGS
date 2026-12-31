import Lean

-- Finite exponent and geometric/index guards only; no FIO theorem formalized.
theorem subplanck_exponent_guard (b : Int) (hb : 990 ≤ b) : 2*b+1000 ≥ 2980 := by omega

theorem power_error_scale (b : Int) : 2*(2*b-1000)-4*b = -2000 := by omega

theorem three_quarter_if_b_one : (2:Int)*1000+1000=3000 := by decide

theorem symplectic_axis_det (a g u : Int) (h : a*(a+u*g)=1) (ha : a*a=1) : a*u*g=0 := by grind

theorem cubic_two_axis_factor (q p a : Int) : q*p*(q*a)=q*q*p*a := by grind

theorem quartic_moyal_guard (k : Nat) (h : 4 < k) : 4 < k+1 := by omega

#print axioms subplanck_exponent_guard
#print axioms power_error_scale
#print axioms three_quarter_if_b_one
#print axioms symplectic_axis_det
#print axioms cubic_two_axis_factor
#print axioms quartic_moyal_guard
