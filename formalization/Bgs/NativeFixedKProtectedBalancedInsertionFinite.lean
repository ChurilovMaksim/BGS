import Lean

/-! Exact fixed-k marker and count arithmetic, not formalization of physical
shadowing, periodic Gibbs estimates or W6 action phases. -/
namespace NativeFixedKProtectedBalancedInsertion

theorem balanced_clock (d r s k : Nat) :
    d + (r + 1) + (k - 1) * s =
    d + r + (k - 1) * s + 1 := by omega

theorem intrinsic_p_marker_distinct (r : Nat) :
    (r + 2) ≠ (r + 1) := by omega

theorem deletion_retains_one (ell : Nat) :
    (ell + 1) - ell = 1 := by omega

theorem allocation_A_total_deleted (r s k : Nat) :
    (r + 1) + (k - 1) * s = r + (k - 1) * s + 1 := by omega

theorem disjoint_allocation_marker
    (r marker : Nat) (hA : marker = r + 2) (hB : marker = r + 1) :
    False := by omega

theorem square_split_pairs (n : Nat) :
    n * (n - 1) + n = n * n := by
  by_cases hn : n = 0
  · simp [hn]
  · have hpos : 0 < n := by omega
    rw [Nat.mul_sub_left_distrib, Nat.mul_one]
    have hle : n ≤ n * n := Nat.le_mul_of_pos_left n hpos
    omega

theorem pair_count_union (n : Nat) :
    n * n + n * n = 2 * (n * n) := by omega

end NativeFixedKProtectedBalancedInsertion
