import Lean

/-! Arithmetic constituents of the global flat-phase delay theorem. These
lemmas do not formalize the probability bounds or the native late-clock input. -/
namespace Bgs.PhysicalStableNativeDelayFinite

theorem projective_distance_factor (n t : Rat) :
  2*n^2-2*t^2=(n+t)*(2*n-2*t) := by grind

theorem two_block_gain_sign (a b s t : Rat) :
  (a*s)^2+((-b)*t)^2=a^2*s^2+b^2*t^2 := by grind

theorem oriented_four_cycle_labels (a b c d : Int) : (b-a)+(c-b)+(d-c)+(a-d)=0 := by omega

theorem paired_digon_labels (a b c d : Int) : (b-a)+(a-b)+(d-c)+(c-d)=0 := by omega

theorem gram_row_two_square (a b c d : Rat) :
 (a*b+c*d)^2+(a*d-b*c)^2=(a^2+c^2)*(b^2+d^2) := by grind

theorem two_by_two_frobenius_fourth (u v w : Rat) :
 (u^2+2*v^2+w^2)^2-((u^2+v^2)^2+2*(u*v+v*w)^2+(v^2+w^2)^2)=2*(u*w-v^2)^2 := by grind

theorem correct_small_ball_budget (p : Rat) (h : 1 ≤ 4*48*p) : 1/192 ≤ p := by grind

theorem signed_form_perturbation (g a b c d : Rat) :
 g*(a-b)-g*(c-d)=g*((a-c)-(b-d)) := by grind

theorem covariance_cost_four_vs_two (a b : Rat) :
 256*(a+b)=128*(2*a+2*b) := by grind

theorem uniform_net_margin (x y c : Rat) (hx : x≥c) (hy : x-y ≤ c/2) : y≥c/2 := by grind

theorem affine_clock_chain (m h b q : Int) (hm : m=h*q+b) :
 m-b=h*q := by omega

theorem constant_mode_for_shifted_jacobian (a b c d u v s t : Int)
 (h₁ : a+c=0) (h₂ : b+d=0) :
 (a*u+b*v)*(c*s+d*t) - (a*s+b*t)*(c*u+d*v)=0 := by
 have hc : c= -a := by omega
 have hd : d= -b := by omega
 rw [hc,hd]; grind

end Bgs.PhysicalStableNativeDelayFinite
