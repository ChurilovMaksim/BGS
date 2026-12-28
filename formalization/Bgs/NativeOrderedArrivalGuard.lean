import Std
namespace Bgs.NativeOrderedArrivalGuard

-- Exact arithmetic supporting the analytic argument, not a proof of WKB.
theorem model_derivative_constants :
    (1+343+(216+512)/2 : Rat)=708 ∧
    (2 : Rat)-708/1000>1 ∧
    (49 : Rat)/2+1/2=25 := by grind

theorem lower_high_count_rank
    (D E r q d b nu p : Int)
    (hD : D ≤ 3*E-p) (hp : 0 ≤ p) (hr : 0 ≤ r)
    (hd : 2*(d-b) ≤ D+r+24*nu)
    (hq : 2*q ≤ 3*(E+r-1)) :
    q+D+r+d-b ≤ 6*(E+r)+12*nu := by omega

theorem pinned_rank_identity (D E b p r : Int)
    (h : D-2*b=E-p) : D+r-2*b=(E+r)-p := by omega

theorem fixed_site_hole_label (k l j x : Int) :
    (2*k*(x+j)+k*l) - (2*k*x+k*l)=2*k*j := by grind

theorem core_area_balance (N d : Rat) (hN : N ≠ 0)
    (h : N*d^4=1) : (d^2)^2=1/N := by grind

theorem separated_side_strip_margin (r : Rat) :
    (r/2)^2-(r/4)^2=(3/16)*r^2 := by grind

theorem positive_uniform_clock_slack (γ : Rat) (h : γ < 1/30) :
    1/2-2*γ > 13/30 ∧ 6*γ < 1/5 ∧ 12*γ < 2/5 := by grind

end Bgs.NativeOrderedArrivalGuard

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.NativeOrderedArrivalGuard.model_derivative_constants
#print axioms Bgs.NativeOrderedArrivalGuard.lower_high_count_rank
#print axioms Bgs.NativeOrderedArrivalGuard.pinned_rank_identity
#print axioms Bgs.NativeOrderedArrivalGuard.fixed_site_hole_label
#print axioms Bgs.NativeOrderedArrivalGuard.core_area_balance
#print axioms Bgs.NativeOrderedArrivalGuard.separated_side_strip_margin
#print axioms Bgs.NativeOrderedArrivalGuard.positive_uniform_clock_slack
