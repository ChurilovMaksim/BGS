import Lean

theorem main_aux_quotient_excess (m k h u j : Nat)
    (hk : k ≤ m) (hh : h = m-k) (hj : j ≤ k) :
    m+u-(k-j) = h+u+j := by omega

theorem macro_physical_lower (m d r : Nat) (hd : d ≤ 2*r*m) (hd' : 0 < d) :
    0 < m := by
  cases m with
  | zero => simp at hd; omega
  | succ m => omega

theorem macro_budget_monotone (k m d r p : Nat) (hk : k ≤ m)
    (hd : r*m ≤ d) (hp : d ≤ p) : r*k ≤ p := by
  exact Nat.le_trans (Nat.mul_le_mul_left r hk) (Nat.le_trans hd hp)

theorem loop_log_visit_count (m k u : Nat) (hk : k ≤ m) :
    m+u-k = (m-k)+u := by omega

theorem singleton_memory_cost (m : Nat) (hm : 1 ≤ m) :
    1+1+2*(m-2) = 2*(m-1) ∨ m=1 := by omega

theorem radial_mean_restore_scalar (N H : Nat) (hn : H ≤ N) :
    (N-H)+H = N := by omega

theorem singleton_group_collision (a b : Nat) (ha : 1 ≤ a) (hb : 1 ≤ b) : 2 ≤ a+b := by omega

#print axioms main_aux_quotient_excess
#print axioms macro_physical_lower
#print axioms macro_budget_monotone
#print axioms loop_log_visit_count
#print axioms singleton_memory_cost
#print axioms radial_mean_restore_scalar
#print axioms singleton_group_collision
