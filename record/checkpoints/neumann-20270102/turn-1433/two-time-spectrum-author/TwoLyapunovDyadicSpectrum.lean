import Std
/-! Exact dyadic boundary and physical rate kernels. The rough Fourier and
Gibbs/dynamical analysis is explicitly in the scientific source. -/
namespace Bgs.TwoLyapunovDyadic

def recsum (f:Nat → Int) : Nat → Int
 | 0 => 0
 | k+1 => recsum f k+f k

theorem finite_moment_without_zero (p:Nat → Int) (n:Nat) :
 recsum (fun k => (k:Int)*(p k-p (k+1))) (n+1)
 = recsum (fun k => p (k+1)) n-(n:Int)*p (n+1) := by
 induction n with
 | zero => simp [recsum]
 | succ n ih =>
   change recsum (fun k => (k:Int)*(p k-p (k+1))) (n+1)
     +((n+1:Nat):Int)*(p (n+1)-p (n+2)) =
     (recsum (fun k => p (k+1)) n+p (n+1))-((n+1:Nat):Int)*p (n+2)
   rw [ih]
   simp only [Int.natCast_succ]
   grind

theorem endpoint_linear_remainder (aa q c ci:Rat) (h:c*ci=1) :
 c*(aa-ci*q)=c*aa-q := by grind

theorem scaled_mixed_zero_axis (u0 v0 u v:Rat) (h:u0=v0) :
 (u-v)-(u0-v0)=u-v := by grind

theorem normalized_face_Radon (z yp zp:Rat) (h2:z*zp=1) :
 (z*yp-1)*zp=yp-zp := by grind

theorem antidiagonal_after_upper_cut (r s d L:Int) (h1:r+s≥d+4*L+1)
 (hd:d≥0) : r>2*L ∨ s>2*L := by omega

theorem low_slips_have_early_coordinate (r s d j L:Int)
 (ha:r+s≤d+j) (hd:100*d≤40*L) (hj:100*j≤105*L) :
 200*r≤145*L ∨ 200*s≤145*L := by omega

theorem triangle_excluded_by_time (r s d j:Int)
 (hj:0≤j) (hl:r+s<d) :
 r+s≠d+j := by omega

theorem late_boundary_zero_on_positive_slips (d:Int) (h:1≤d) :
 max (1-d) 0=0 := by omega

theorem dyadic_rough_gain : (99:Rat)/100-(1-99/100)=98/100 := by native_decide
theorem second_face_gain_not_absolute : (99:Rat)/100>(98:Rat)/100 := by native_decide
theorem double_period_square_budget :
 (98:Rat)/100-97/100*(1000006/1000000)-97/100/1762>88/10000 := by native_decide
theorem double_period_modulus_budget :
 (98:Rat)/100-194/100*(1000006/1000000)/2-194/100/1762>88/10000 := by native_decide
theorem full_sweep_expanded_genuine_prefix :
 (15:Rat)/1000 - (4/10)/(50*(1762/1000))>104/10000 := by native_decide
theorem removed_low_threshold_margin :
 (196:Rat)/100-(4/10+98/100*(4/10+105/100))*(1000006/1000000)>138/1000 := by native_decide
#check finite_moment_without_zero
#check scaled_mixed_zero_axis
#check normalized_face_Radon
#check double_period_modulus_budget
end Bgs.TwoLyapunovDyadic
