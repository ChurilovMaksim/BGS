import Std
/-! Exact finite algebraic kernels for the two nonlinear variable changes,
directional scale and magnitude bookkeeping. No axiom for an oscillatory
integral or for the conclusion is imported. -/
namespace Bgs.RoughHyperbolicTraceFinite

theorem terminal_hyperbolic_rescaling (r v n u z : Rat) (h : r*v=n) :
 n*u*z = r*v*u*z := by rw [h]

theorem normalized_covariant_product (u z r s : Rat) (h : r*s=1) :
 (s*u)*(r*z)=u*z := by grind

/-- Ratio of the post-shear amplitude to unit Jacobian. -/
theorem first_transformed_amplitude (m slope residual : Rat) (h : m=slope*(1+residual)) :
 m-slope=slope*residual := by grind

/-- Finite analogue of the change in dy/y at one hard endpoint. -/
theorem second_log_ratio (z slope y ratio : Rat) (h : z=ratio*y*slope) :
 z-y*slope=(ratio-1)*y*slope := by grind

theorem endpoint_linearized_derivative (lo hi u : Rat) :
 u*(hi-lo) = hi*u-lo*u := by grind

theorem cutoff_never_uses_zero (z e : Rat) (h:1-e≤z) (he:e<1) : 0<z := by grind

theorem square_trace_difference (x y : Rat) : x*x-y*y=(x-y)*(x+y) := by grind

theorem exponent_after_weight (s t u : Rat) :
 s-t-u = s-(u+t) := by grind

theorem all_root_square_margin :
 (492:Rat)/1000 -(490004/1000000) -(557/1000000)>1/1000 := by native_decide
theorem true_outer_face_budget :
 min ((99:Rat)/100-49701/100000) (49699/100000)>492/1000 := by native_decide
theorem directional_Holder_high_budget :
 (99:Rat)/100*(1-49701/100000)>492/1000 := by native_decide
theorem original_pair_budget :
 (1006:Rat)/1000*(1-2/10^7)-(49/100)*(1+4/10^7+1/100000)>51/100 := by native_decide
#check first_transformed_amplitude
#check second_log_ratio
#check all_root_square_margin
end Bgs.RoughHyperbolicTraceFinite
