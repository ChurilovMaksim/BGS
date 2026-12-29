import Std
/-! Quantized positive-mass and Rayleigh witnesses only. No analytic normality is formalized here. -/
namespace Bgs.SingleOccupancy
theorem loss_to_witness (ray loss target : Int) (h : target ≤ ray + loss) :
    target-loss ≤ ray := by omega
theorem centered_near_block (total mean k d : Int) (hk : 0 ≤ k)
    (h : 4*mean ≤ total) :
    total*k-4*d ≤ (2*total-4*mean)*k-4*d := by
  have hh : total ≤ 2*total-4*mean := by omega
  have hm := Int.mul_le_mul_of_nonneg_right hh hk
  omega
theorem scalar_scale_square (n m a : Nat) :
    (n*m)^2 ≤ a^2 ↔ n*m ≤ a := by
  constructor
  · intro h
    by_cases h' : n*m ≤ a
    · exact h'
    · have hlt : a < n*m := by omega
      have h1 := Nat.pow_lt_pow_left hlt (by decide : 2 ≠ 0)
      omega
  · intro h
    exact Nat.pow_le_pow_left h 2
theorem increment_variance (linear diagonal off : Nat) :
    linear + 4*diagonal + 2*off ≥ linear + 2*(diagonal+off) := by omega
theorem shell_count_from_positive_diagonal (off diag small total c : Nat)
    (hs : small ≤ off+diag) (hb : total ≤ c*small) :
    total ≤ c*(off+diag) := Nat.le_trans hb (Nat.mul_le_mul_left c hs)
end Bgs.SingleOccupancy
#print axioms Bgs.SingleOccupancy.loss_to_witness
#print axioms Bgs.SingleOccupancy.centered_near_block
#print axioms Bgs.SingleOccupancy.scalar_scale_square
#print axioms Bgs.SingleOccupancy.increment_variance
#print axioms Bgs.SingleOccupancy.shell_count_from_positive_diagonal
