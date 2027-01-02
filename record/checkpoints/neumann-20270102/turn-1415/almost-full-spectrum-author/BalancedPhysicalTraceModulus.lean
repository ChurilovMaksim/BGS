import Std
/-! Finite signed-label and near-zero clipping obligations for the true
calendar-modulus readout. The orbit/trace comparison is analytic. -/
namespace Bgs.BalancedPhysicalTraceModulus

def kfloor (m s d r : Int) : Int := (m+s-d-r)/2
def kceil (m s d r : Int) : Int := (m+s-d-r+1)/2

theorem balanced_floor_error (m s d r : Int) :
 -1 ≤ 2*(kfloor m s d r+r)-(m+r+s-d) ∧
 2*(kfloor m s d r+r)-(m+r+s-d)≤0 := by unfold kfloor; omega
theorem balanced_ceil_error (m s d r : Int) :
 0 ≤ 2*(kceil m s d r+r)-(m+r+s-d) ∧
 2*(kceil m s d r+r)-(m+r+s-d)≤1 := by unfold kceil;omega

theorem both_true_lengths_floor (m s d r : Int) (h : 2≤r+s-d) :
 2*(kfloor m s d r+r)≥m ∧ 2*(m-kfloor m s d r+s-d)≥m := by unfold kfloor;omega
theorem both_true_lengths_ceil (m s d r : Int) (h : 2≤r+s-d) :
 2*(kceil m s d r+r)≥m ∧ 2*(m-kceil m s d r+s-d)≥m := by unfold kceil;omega

theorem signed_negative_overhang_Q (s d:Int) (hs : 0≤s) (hd:0≤d) :
 d+max 0 (d-s)≤2*d := by omega
theorem signed_negative_overhang_B (r s d:Int) (hs:0≤s) (hd:0≤d) :
 (d+r)+max d (s-d)≤r+s+2*d := by omega

theorem clipped_sqrt_square (x y : Rat) (hx : 0≤x) (hxy : x≤y) :
 (y-x)*(y-x)≤y*y-x*x := by
 have hp := Rat.mul_le_mul_of_nonneg_right hxy hx
 have hq : y*y-x*x-(y-x)*(y-x)=2*(y*x-x*x) := by grind
 grind

theorem target_sensitive_square (x y : Rat) (h : x≤y+1) : x+y≤2*(1+y) := by grind
theorem clipped_signs_safe (T r e : Int) (hT:0≤T) (he:0≤e)
 (lo:T-e ≤ r) (hi:r≤T+e) : T-e≤max 0 r ∧ max 0 r≤T+e := by omega
theorem balance_case_needed : kfloor 20 1 4 5=6 ∧ 20-20/2+1-4<20/2 := by decide
theorem full_modulus_signed_budget :
 (1006:Rat)/1000*(1-2/10^7)-(98/100)*(1+4/10^7+2/100000)>258/10000 := by native_decide
theorem near_full_modulus_error_weight :
 (492:Rat)/1000-490004/1000000-557/1000000>1/1000 := by native_decide
#check both_true_lengths_floor
#check clipped_sqrt_square
#check signed_negative_overhang_Q
end Bgs.BalancedPhysicalTraceModulus
