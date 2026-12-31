import Lean

/-! Finite contents of the actual Heisenberg doublet matching criterion. No
point-process convergence, arithmetic Floquet input or asymptotic is postulated. -/
namespace Bgs.PhysicalHeisenbergDoubletInverseFinite

theorem odd_tower_calendar (n : Nat) : (41^n)%4=1 := by
  induction n with
  | zero => decide
  | succ n ih => rw [Nat.pow_succ]; omega

theorem positive_date_count (k : Nat) :
 ((7*(4*k+1)-1)/4+1)-(5*(4*k+1)/4+1)=(4*k+1-1)/2 := by omega

theorem cluster_pair_budget (u : Nat) : (41*u-5*u)/2=18*u := by omega

theorem half_matching_certificate (r k n : Nat) (h : 2*r ≤ k) (g : k ≤ 2*n) : r ≤ n := by omega

theorem column_absorbs_half (k a b : Nat) (h : k*a ≤ b) : 2*(k*a) ≤ 2*b := by omega

theorem circling_weight_bound (w n k p : Rat) (hpos : 0 ≤ w)
    (h : p ≤ 2*k*w) (hh : k ≤ 2*n) : p ≤ 4*n*w := by
  have hu := Rat.mul_le_mul_of_nonneg_right hh hpos; grind

theorem zero_at_one_or_zero (k : Int) (h : k=0 ∨ k=1) : k*(k-1)*(7-2*k)=0 := by rcases h with h|h <;> simp [h]

theorem count_two_or_three (k : Int) (h : k=2 ∨ k=3) : k*(k-1)*(7-2*k)=6 := by rcases h with h|h <;> simp [h]

theorem count_higher (k : Int) (h : 4≤k) : k*(k-1)*(7-2*k)≤0 := by
  have hp := Int.mul_nonneg (show 0≤k by omega) (show 0≤k-1 by omega)
  exact Int.mul_nonpos_of_nonneg_of_nonpos hp (by omega)

theorem projective_swap_distance (n : Int) : 2*n*n-2*(n-4)*(n-4)=16*(n-2) := by grind

theorem intensity_swap_identity (a b c d : Rat) :
 ((a+c)^2+(b+d)^2)-((a-c)^2+(b-d)^2)=4*(a*c+b*d) := by grind

theorem diagonal_pair_sign (a b x y : Rat) : a*(x-y)-b*(x-y)=(a-b)*(x-y) := by grind

theorem exact_native_constant_small : 7*7*2 < 10*10 := by decide

theorem endpoint_level24_useful : 1000*10*(41^24)^2 < 26*10^80 := by decide

theorem endpoint_level25_outside : 10*(41^25)^2 > 10^80 := by decide

theorem first_level_nonzero_sector : 9*(41:Nat)/41=9 ∧ (41-1)/2=20 ∧ 41^2=1681 := by decide

end Bgs.PhysicalHeisenbergDoubletInverseFinite
