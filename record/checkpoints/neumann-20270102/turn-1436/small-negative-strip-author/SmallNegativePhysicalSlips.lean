import Std
/-! Exact finite geometry and physically different normalization kernels.
Global foliation distortion and Gibbs/W6 comparisons are in the analytic proof. -/
namespace Bgs.SmallNegativePhysicalSlips

theorem true_moving_axis_box (x ell r r_inv step : Rat)
 (hh:r*r_inv=1) (h:step≤r) (hr:0≤r_inv) (hx:0≤x)
 (hell:0≤ell) : step*(r_inv*x*ell)≤x*ell := by
 have hb := Rat.mul_le_mul_of_nonneg_right h (Rat.mul_nonneg (Rat.mul_nonneg hr hx) hell)
 have he : r*(r_inv*x*ell)=x*ell := by grind
 rw [he] at hb
 exact hb

theorem row_measure_two_calendars (a b c d:Rat) :
 (a+b)*(c+d)-a*c=a*d+b*c+b*d := by grind

theorem actual_first_negative_implies_long_partner (r s d j:Int)
 (hj:0≤j) (hh:0<r+s-d-j+1) : s≥d+(-r) := by omega

theorem two_negatives_can_fail (r s d j:Int)
 (hr:r<0) (hs:s<0) (hd:1≤d) (hj:0≤j) : max (r+s-d-j+1) 0=0 := by omega

theorem count_clock_vs_per_clock (N base:Rat) :
 N*(N*base)/N=N*base ∨ N=0 := by
 by_cases h:N=0
 · exact Or.inr h
 · left
   rw [Rat.mul_comm N (N*base),Rat.mul_div_cancel h]

theorem small_negative_budget :
 (98:Rat)/100-(97/100)*(1000006/1000000)-5/10000>9/1000 := by native_decide
theorem large_prefix_negative_canonical_budget :
 (198:Rat)/100-(148/100)*(1000006/1000000)-5/10000>499/1000 := by native_decide
theorem canonical_antidiagonal_margin :
 (296:Rat)/100-(148/100+98/100*(148/100+1/100))*(1000006/1000000)>197/10000 := by native_decide
theorem canonical_axis_margin :
 (198:Rat)/100-(148/100)*(1000006/1000000)>4999/10000 := by native_decide
theorem canonical_tilt_margin :
 2-(148:Rat)/100*(1000006/1000000)>5199/10000 := by native_decide
theorem case_splits_stable_under_strict_margin :
 min ((197:Rat)/10000) (4999/10000)>12/1000 := by native_decide

#check true_moving_axis_box
#check actual_first_negative_implies_long_partner
#check canonical_antidiagonal_margin
end Bgs.SmallNegativePhysicalSlips
