import Std
/-! Genuine finite kernels in the argument. Approximation of the infinite
packet dynamics, orbit stationary phase, and Cauchy integration are analytic
parts of the accompanying proof. -/
namespace Bgs.NativeSummableSpectralBridge

def sumR (f : Nat → Rat) : Nat → Rat
 | 0 => 0
 | n+1 => sumR f n + f n

theorem finite_geometric (q : Rat) (n : Nat) :
 (1-q)*sumR (fun j => q^j) n = 1-q^n := by
 induction n with
 | zero => simp [sumR]; native_decide
 | succ n ih =>
   simp only [sumR,Rat.pow_succ]
   grind

theorem divide_at_prefix (f : Nat → Rat) (b n : Nat) :
 sumR f (b+n)=sumR f b + sumR (fun j => f (b+j)) n := by
 induction n with
 | zero => simp only [Nat.add_zero, sumR]; grind
 | succ n ih =>
   simp only [sumR]
   grind

theorem finite_sum_monotone (f g : Nat → Rat) (h : ∀j, f j ≤ g j) (n : Nat) :
 sumR f n ≤ sumR g n := by
 induction n with
 | zero => exact Rat.le_refl
 | succ n ih =>
   simp only [sumR]; have hh := h n; grind

theorem separate_prefix_and_tail (f : Nat → Rat) (b n : Nat) (u v : Rat)
 (hf : sumR f b ≤ u) (ht : sumR (fun j => f (b+j)) n ≤ v) :
 sumR f (b+n) ≤ u+v := by
 rw [divide_at_prefix];grind

theorem square_difference_upper (a b e : Rat) (hs : 0 ≤ a+b) (he : a-b ≤ e) :
 a*a-b*b ≤ e*(a+b) := by
 have h := Rat.mul_le_mul_of_nonneg_right he hs
 have q : (a-b)*(a+b)=a*a-b*b := by grind
 rw [q] at h; exact h

theorem entropy_weight_product (a w q : Rat) (h : w*a=q) :
 ∀ n : Nat, w^n*a^n=q^n := by
 intro n; induction n with
 | zero => simp
 | succ n ih =>
   simp only [Rat.pow_succ];grind

theorem corrected_contour_above_inner : (2:Rat)/5-172/1000>1/5 := by native_decide
theorem true_old_radius_fails_entropy : (1:Rat)/2*(2414/1000)>1 := by native_decide
theorem new_radius_absorbs_exponential_clock_count :
 (2:Rat)/5*(2415/1000)/(1-201/10000) < 986/1000 := by native_decide
theorem genuine_resolvent_Neumann_margin :
 (10:Rat)^16/(10^30)<1/(10^13) := by native_decide
theorem wider_true_early_exterior_slack :
 (99999:Rat)/100000/8-1/100-2*(50001/1000000) > 13/1000 := by native_decide
theorem macro_active_hinge (r s d j L : Int) (hr:8*r ≥ L) (hs:8*s ≥ L)
 (hd:10*d≤L) (hj : 10*j≤L) (hp : L≥0) : r+s-d-j+1>0 := by omega
theorem macro_flag_length_positive (s d L : Int) (hs:8*s≥L) (hd:10*d≤L)
 (hp:L>0) : s-d>0 := by omega

#check finite_geometric
#check separate_prefix_and_tail
#check square_difference_upper
#check macro_active_hinge
end Bgs.NativeSummableSpectralBridge
