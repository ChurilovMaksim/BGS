import Lean

theorem balanced_partition_remainder (N k d r : Nat)
    (h : N = k*d+r) : (k-r)*d+r*(d+1)=N ∨ k<r := by
  by_cases hr : r ≤ k
  · left
    rw [Nat.mul_add, Nat.mul_one]
    calc
      (k-r)*d + (r*d+r) = ((k-r)*d+r*d)+r := by omega
      _ = ((k-r)+r)*d+r := by rw [Nat.add_mul]
      _ = N := by rw [Nat.sub_add_cancel hr, ← h]
  · right; omega

theorem rectangular_block_residual (d : Nat) :
    (d+1)*(d+1)-d*d = 2*d+1 := by
  simp only [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]
  omega

theorem group_total_visit (a b c d : Nat) :
    (a+b)+(c+d)=(a+c)+(b+d) := by omega

theorem singleton_choice_no_fine_repeat (m : Nat) :
    m-m=0 := by omega

theorem common_mask_count (a b r : Nat) (h : r ≤ a+b) :
    (a+b-r)+r=a+b := by omega

theorem residual_color_normalization (N p q : Nat) (h : N=p*q) (_hp : 0<p) :
    p*q=N := h.symm

#print axioms balanced_partition_remainder
#print axioms rectangular_block_residual
#print axioms group_total_visit
#print axioms singleton_choice_no_fine_repeat
#print axioms common_mask_count
#print axioms residual_color_normalization
