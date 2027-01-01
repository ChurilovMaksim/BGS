import Std
/-! Bounded exact algebra only; no analytic inequalities, physical proof or spectral closure. -/
theorem exact_cutoff_common_weight (g h p s k cd c1 : Rat)
    (_hp : p ≠ 0) (hsk : s+k ≠ 0) (hgh : g/(s+k)=h/p) :
  g*(cd-c1*s/(s+k))=(cd-c1)*g+c1*k*h/p := by grind

theorem cutoff_gap_positive_factor (Td T : Rat) :
  (Td-1)*(Td-1)-(Td-T)*(Td-T)=(T-1)*(2*Td-T-1) := by grind

theorem exact_symmetric_odd_pair (a b c : Rat) :
  (a+b+c)+(a-b+c)=2*(a+c) := by grind

theorem even_shift_degree_accept (j l : Nat) (hl : 2 ≤ l) :
  2*j+2 ≤ 2*j+l := by omega

theorem cutoff_saturation_zero (k : Rat) (_h : k ≠ 0) :
  (0:Rat)/(0+k)=0 := by grind

#print axioms exact_cutoff_common_weight
#print axioms cutoff_gap_positive_factor
#print axioms exact_symmetric_odd_pair
#print axioms even_shift_degree_accept
#print axioms cutoff_saturation_zero
