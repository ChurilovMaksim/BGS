import Std
/-! Exact finite/rational algebra only. No analytic packet or physical graph formalized. -/
theorem parallel_phase_derivative (x y n xp yp : Rat) (u v : Rat) :
    (x*v-y*u)-((xp+n)*v-(yp-n)*u)
      = (x-xp-n)*v-(y-yp+n)*u := by grind

theorem vertical_intersection_cancel (s t L A : Rat)
    (hL : L≠0) (hJ : 1-s*t≠0) :
    (A*(1-s*t))/(L*(1-s*t))=A/L := by
  grind

theorem sequential_colour_partition_three (a b c : Rat) :
    a+(1-a)*b+(1-a)*(1-b)*c+(1-a)*(1-b)*(1-c)=1 := by grind

theorem balanced_lag_count (kp km L : Nat) :
    kp*(km*L)=km*(kp*L) := by
  rw [← Nat.mul_assoc, Nat.mul_comm kp km, Nat.mul_assoc]

theorem capacity_exponent (a r N : Nat) (hr : 5*a>3)
    (_hN : N>0) : 5*a*r > 3*r ∨ r=0 := by
  by_cases h : r=0
  · exact Or.inr h
  · exact Or.inl (by
      have hh : 3*r < (5*a)*r := Nat.mul_lt_mul_of_pos_right hr (Nat.pos_of_ne_zero h)
      simpa [Nat.mul_assoc] using hh)

#print axioms parallel_phase_derivative
#print axioms vertical_intersection_cancel
#print axioms sequential_colour_partition_three
#print axioms balanced_lag_count
#print axioms capacity_exponent
