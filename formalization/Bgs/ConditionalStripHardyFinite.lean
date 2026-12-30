import Lean

/-! Finite algebraic kernels for the strip-exit coupling. The Green, Fourier,
analytic-disc, sharp Hardy and limit assertions are not formalized here. -/
namespace Bgs.ConditionalStripHardy

theorem common_sinh_numerator (A B : Rat) :
 (B*B-A*A)+(A*A-1)=B*B-1 := by grind

theorem green_mass_numerator (L v : Rat) : (L+v)-(L-v)=2*v := by grind

theorem endpoint_martingale (v L : Rat) : (L-v)*0 + v*L=L*v := by grind

theorem edge_variance (v L : Rat) :
 (L-v)*v*v+v*(L-v)*(L-v)=L*v*(L-v) := by grind

theorem joint_transport_cost (h v L : Rat) (hh : h=L*v*(L-v)) :
 h+((L-v)*v*v+v*(L-v)*(L-v))=2*L*v*(L-v) := by grind

theorem endpoint_coupling_is_fixed (v L : Rat) (hv : v=0 ∨ v=L) : v*(L-v)=0 := by
 rcases hv with a|a <;> grind

theorem two_coordinate_variances_nonneg (v L : Rat) (hv : 0≤v) (hb : v≤L) :
 0≤v*(L-v) := Rat.mul_nonneg hv (by grind)

theorem sharp_halving (s out : Rat) (h : s≤2*out) (hp : out=0) : s≤0 := by grind

theorem stop_probability_from_symmetric_exit (h k e : Rat) (hp : 0≤e)
 (hall : h=2*k) : h≤2*(k+e) := by grind

theorem lower_edge_loss_consistency (total parent upper lower : Rat)
 (h : total=parent) (hh : upper+lower=total) : lower-parent= -upper := by grind

theorem conditional_variance_upper (v L : Rat) (hv : 0≤v) (hl : v≤L) : v*v≤L*v := by
 have h:=Rat.mul_nonneg hv (show 0≤L-v by grind)
 grind

theorem mean_clipping_change (old capped other : Rat) :
 (old-other)-(capped-other)=old-capped := by grind

theorem edge_kernel_has_positive_pair_weights (α β x y : Rat)
 (hα : 0≤α) (hβ : 0≤β) (hx : 0≤x) (hy : 0≤y) : 0≤α*x+β*y := by
 have h1:=Rat.mul_nonneg hα hx
 have h2:=Rat.mul_nonneg hβ hy
 grind
end Bgs.ConditionalStripHardy
#print axioms Bgs.ConditionalStripHardy.common_sinh_numerator
#print axioms Bgs.ConditionalStripHardy.green_mass_numerator
#print axioms Bgs.ConditionalStripHardy.endpoint_martingale
#print axioms Bgs.ConditionalStripHardy.edge_variance
#print axioms Bgs.ConditionalStripHardy.joint_transport_cost
#print axioms Bgs.ConditionalStripHardy.endpoint_coupling_is_fixed
#print axioms Bgs.ConditionalStripHardy.two_coordinate_variances_nonneg
#print axioms Bgs.ConditionalStripHardy.sharp_halving
#print axioms Bgs.ConditionalStripHardy.stop_probability_from_symmetric_exit
#print axioms Bgs.ConditionalStripHardy.lower_edge_loss_consistency
#print axioms Bgs.ConditionalStripHardy.conditional_variance_upper
#print axioms Bgs.ConditionalStripHardy.mean_clipping_change
#print axioms Bgs.ConditionalStripHardy.edge_kernel_has_positive_pair_weights
