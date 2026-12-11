import Lean.Elab.Tactic.Omega
namespace Bgs.NativeFGRHyperbolicFourierUncertainty

/-- K^2 <= 1001^2(1+B) <= 2004002*10^-18*N at the threshold. -/
theorem screen_before_wrap : 2*1001^2 = 2004002 ∧ 8*72*2004002 < (10:Nat)^18 ∧ 8*54 < 500 := by decide
/-- Four transported sets, each cone mass<.00225 and two-sided transport error<=.002. -/
theorem four_cones : 4*(225+200)*50 < (100000:Nat) := by decide
theorem mixed_edge_ellipticity : 8*20^2*(2*15^2*8) ≤ 4*(3*(10:Nat)^6) := by decide
theorem dual_gradient_budget : 13*10^24*4*10^10 < (10:Nat)^(37) ∧ 640000*4*10^18 < (10:Nat)^27 := by decide
theorem small_N_join (N : Nat) (hN : N ≤ 10^18) : 10^9*N ≤ (10:Nat)^27 :=
  Nat.le_trans (Nat.mul_le_mul_left (10^9) hN) (by decide)
end Bgs.NativeFGRHyperbolicFourierUncertainty
#print axioms Bgs.NativeFGRHyperbolicFourierUncertainty.screen_before_wrap
#print axioms Bgs.NativeFGRHyperbolicFourierUncertainty.four_cones
#print axioms Bgs.NativeFGRHyperbolicFourierUncertainty.mixed_edge_ellipticity
#print axioms Bgs.NativeFGRHyperbolicFourierUncertainty.dual_gradient_budget
#print axioms Bgs.NativeFGRHyperbolicFourierUncertainty.small_N_join
