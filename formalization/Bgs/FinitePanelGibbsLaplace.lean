import Std

/-! Guards and interpolation algebra for an existential finite-panel *Laplace*
witness for the literal full-circle Gibbs resampling residual. No missing
asymptotic-residual assertion or complete DLR proof is represented here. -/
namespace Bgs.FinitePanelGibbs
set_option maxHeartbeats 0

theorem barrier_mass_guard :
    (975/10^13 : Rat)*(1325/1000)*612^2 / (4*(9/10)^2) < 15/10^6 := by grind

theorem cage_margin_guard :
    (41/5 : Rat)/1600 < (40-1999/50)/2 ∧
     (39/8 : Rat)*(41/5) < 1999/50 ∧ (1999/50 : Rat) < 5*(41/5) := by grind

theorem native_transport_guards :
    (41/5 : Rat)*(965/10^7)<1/4 ∧
    (41/5 : Rat)*(353/10^9)<1/4 ∧
    (41/5 : Rat)*(1345/10^12)<1/4 ∧
    (233/1000 : Rat)+1614/10^5<1/4 ∧
    (5/4 : Rat)*(3/100000)<1/128 := by grind

theorem mark_guards :
    (1 : Rat)-(98/1000)*(1-1/1000) < 903/1000 ∧
    (1 : Rat)-1/10-2/2000 = 899/1000 ∧
    (2+40*(22/7 : Rat))/20 < 7 ∧ (7/10^4 : Rat)<1/1000 := by grind

theorem strict_full_gibbs_residual_margin :
    (899/1000 : Rat)-1/1000-(1/8)*(903/1000)^32-(7/8)*(903/1000)^40-1/128
      > 8706/10000 := by grind

theorem exceeds_recorded_target : (8706/10000 : Rat) > 7344/10000 := by grind

/-- Elementary scalar recursion behind the uniform one-site product bound,
with no independence hypothesis. -/
theorem one_more_site (e q D z prev z0 : Rat)
    (_he : 0 ≤ e) (hq : 0 ≤ q) (hq' : q ≤ 1) (hD : 0 ≤ D)
    (hprev : -D ≤ prev - z0 ∧ prev - z0 ≤ D)
    (hlast : -e ≤ z - q*prev ∧ z - q*prev ≤ e) :
    -(D+e) ≤ z - q*z0 ∧ z - q*z0 ≤ D+e := by
  have lo := Rat.mul_le_mul_of_nonneg_left hprev.1 hq
  have hi := Rat.mul_le_mul_of_nonneg_left hprev.2 hq
  have cap := Rat.mul_le_mul_of_nonneg_right hq' hD
  constructor <;> grind

end Bgs.FinitePanelGibbs
#print axioms Bgs.FinitePanelGibbs.strict_full_gibbs_residual_margin
#print axioms Bgs.FinitePanelGibbs.one_more_site
