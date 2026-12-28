import Std

/-! Finite algebraic kernels accompanying separated multishore monitoring
and the exact short coarse-window obstruction. Actual W6 quantum/classical
estimates and analytical Fourier tails are not formalized by these lemmas. -/
namespace Bgs.MultishoreMonitorCoarseFinite

/-- A nonzero integer hop from a later separated block cannot coincide with
an earlier hop whose magnitude is less than the separating ratio. -/
theorem separated_positive_hop (a b k : Int)
    (ha : 1≤a) (hb : b≤233) (hk : 234≤k) : k*a≠b := by
  have h0 : 0≤k := by omega
  have hka := Int.mul_le_mul_of_nonneg_left ha h0
  simp at hka
  omega

/-- A fixed sixth shore and its predecessors lie within the explicit native
coefficient budget, even with alternating signs (magnitudes are used). -/
theorem weight_budget : (1+257+257^2+257^3+257^4+257^5 : Nat)≤2000000000000 := by decide

/-- Exact source transformed-hop arithmetic and two primitive-label combinations. -/
theorem primitive_labels :
   (3*1-4*(-1):Int)=7 ∧ (3*0-4*1:Int)= -4 ∧
   5*(-4)+3*7= (1:Int) ∧ 5*3+3*(-5)=(0:Int) ∧
   7*(-4)+4*7=(0:Int) ∧ 7*3+4*(-5)=(1:Int) := by decide

/-- Same-signed cyclic permutation preserves product weights. -/
theorem cyclic_products_three (a b c : Int) : a*b*c=b*c*a := by grind

/-- Two sequential coarse-monitor losses of size at most e and 2e give
exact squared total loss at most the stated factor 5. -/
theorem coarse_squared_loss (a b e : Int)
    (ha : 0≤a ∧ a≤e) (hb : 0≤b ∧ b≤2*e) (he : 0≤e) : a*a+b*b≤5*e*e := by
  have ha1:=Int.mul_le_mul_of_nonneg_right ha.2 ha.1
  have ha2:=Int.mul_le_mul_of_nonneg_left ha.2 he
  have hb1:=Int.mul_le_mul_of_nonneg_right hb.2 hb.1
  have hb2:=Int.mul_le_mul_of_nonneg_left hb.2 (by omega : 0≤2*e)
  grind

end Bgs.MultishoreMonitorCoarseFinite
#print axioms Bgs.MultishoreMonitorCoarseFinite.separated_positive_hop
#print axioms Bgs.MultishoreMonitorCoarseFinite.weight_budget
#print axioms Bgs.MultishoreMonitorCoarseFinite.primitive_labels
#print axioms Bgs.MultishoreMonitorCoarseFinite.cyclic_products_three
#print axioms Bgs.MultishoreMonitorCoarseFinite.coarse_squared_loss
