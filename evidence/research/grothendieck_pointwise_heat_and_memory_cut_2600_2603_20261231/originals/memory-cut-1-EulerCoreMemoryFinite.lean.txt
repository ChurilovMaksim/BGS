import Lean

theorem quotient_excess (m k l h : Nat) (hm : k ≤ m) (hl : l ≤ k)
    (hh : h = m-k) : m-l = h+(k-l) := by omega

theorem branch_excess (m k b : Nat) (h : Nat) (hh : m = k+h)
    (hb : k+b ≤ m) : b ≤ h := by omega

theorem memory_cost_exponent (r : Nat) (hr : 2 ≤ r) :
    1+1+2*(r-2) = 2*(r-1) := by omega

theorem valence_two_count (m k b h : Nat) (hh : m=k+h) (hb : b≤k) :
    m-(k-b) = b+h := by omega

theorem root_row_factor (n : Nat) (hn : 1 ≤ n) : n ≤ 2^(n-1) := by
  induction n with
  | zero => omega
  | succ n ih =>
    cases n with
    | zero => decide
    | succ n =>
      have h := ih (by omega)
      simp only [Nat.succ_sub_one] at h ⊢
      rw [Nat.pow_succ]
      omega
