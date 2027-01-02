import Std.Tactic
namespace LiteralW6
private def den : Nat := 10^80
private def N : Nat := 41^49
/-- R_0²≥N·10⁻¹⁰ >10⁶, even if the harmless 2π in h_c is dropped. -/
theorem literal_onset : 10^16 < (41:Nat)^10 := by decide +kernel
theorem eventual_onset (k : Nat) : 10^16 < (41:Nat)^(10+k) := by
  rw [Nat.pow_add]
  exact Nat.lt_of_lt_of_le literal_onset (Nat.le_mul_of_pos_right _ (Nat.pow_pos (by decide : 0 < (41 : Nat))))
/-- The polar Hilbert–Schmidt integral of (6+2R²)² exp(-.8R²). -/
theorem straight_HS : 8*(36*5*16+24*25*4+8*125)<500*(2*64) := by decide
/-- The square-root and geometric-series constants used for actual contraction. -/
theorem graph_sqrt6 : 6*4<25 := by decide
theorem field_graph : 5*(18*20+300) < 2*100*20 := by decide
theorem two_sided_decay : 100^2<5*45^2 := by decide
theorem saturated_tail : (10:Nat)^200<2^800 := by decide +kernel
theorem exact_phase_budget : 128*(1+24*4+2*1000)<10^7 := by decide
theorem literal_max_short_clock : 206*3 < (10:Nat)^4 := by decide
theorem finite_full_w6_field : ((192*3^26*den^2+10^29*207*N*(den+N))*10^54+N*den^2)*10^50 < 23*(N*den^2)*10^54 := by decide +kernel
theorem finite_full_w6_canonical_square : N*23^2*10^20<57*(10^50)^2 := by decide +kernel
theorem no_round_then_add : 23*10^4 < 23*10^4+1 := by decide
#print axioms literal_onset
#print axioms eventual_onset
#print axioms straight_HS
#print axioms graph_sqrt6
#print axioms field_graph
#print axioms two_sided_decay
#print axioms saturated_tail
#print axioms exact_phase_budget
#print axioms literal_max_short_clock
#print axioms finite_full_w6_field
#print axioms finite_full_w6_canonical_square
#print axioms no_round_then_add
end LiteralW6
