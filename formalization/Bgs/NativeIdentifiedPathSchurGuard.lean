import Lean

namespace Bgs.IdentifiedPathSchur

/-- Each incidence count costs at most exponentially in its count. -/
theorem degree_le_power (n : Nat) : n ≤ 2 ^ n := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [Nat.pow_succ]
    have p : 0 < (2 : Nat)^n := Nat.pow_pos (by decide)
    omega

/-- The diagonal product along any simple path costs only exponentially
in the sum of its vertex incidences, not in the number of ambient variables. -/
theorem diagonal_product (l : List Nat) : l.prod ≤ 2 ^ l.sum := by
  induction l with
  | nil => decide
  | cons n t ih =>
    simp only [List.prod_cons, List.sum_cons, Nat.pow_add]
    exact Nat.mul_le_mul (degree_le_power n) ih

theorem path_bound_of_incidence (l : List Nat) (r : Nat) (h : l.sum ≤ 2*r) :
    l.prod ≤ 2 ^ (2*r) := by
  exact Nat.le_trans (diagonal_product l) (Nat.pow_le_pow_right (by decide) h)

/-- The nontrivial blocks of a path partition use at most twice its rank
in active positions. -/
theorem active_count_le_twice_rank (bs : List Nat)
    (h : ∀ b ∈ bs, 2 ≤ b) :
    bs.sum ≤ 2 * (bs.map (fun b => b - 1)).sum := by
  induction bs with
  | nil => decide
  | cons n rest ih =>
    have hn : 2 ≤ n := h n (by simp)
    have hr : ∀ b ∈ rest, 2 ≤ b := by
      intro b hb
      exact h b (List.mem_cons_of_mem _ hb)
    have rest_le := ih hr
    simp only [List.sum_cons, List.map_cons]
    omega

theorem rank_three_active_count (bs : List Nat)
    (h : ∀ b ∈ bs, 2 ≤ b) (hs : (bs.map (fun b => b - 1)).sum = 3) :
    bs.sum ≤ 6 := by
  have b := active_count_le_twice_rank bs h
  omega

-- For t>=2 clumps, one multiplication pays at least the sum of ranks.
theorem two_clump_half_power (t j : Int) (ht : 2 ≤ t) (hj : 3*t ≤ j) :
    1+2*t-j ≤ -1 := by omega

end Bgs.IdentifiedPathSchur
