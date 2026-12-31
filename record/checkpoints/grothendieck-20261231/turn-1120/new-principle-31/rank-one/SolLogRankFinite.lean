import Mathlib
/-! Scalar finite guards for the log-rank Sol comparator. No representation
stability, unitary products or asymptotic physical claims are formalized. -/
namespace SolLogRankFinite

theorem bloch_gap (x z s : ℝ) (h : x^2+z^2≤1) :
    s^2/2 ≤ max (s^2*(1-x^2)) (s^2*(1-z^2)) := by
  have hs : 0 ≤ s^2 := sq_nonneg s
  have hxz : s^2*(x^2+z^2) ≤ s^2 := by
    exact (mul_le_mul_of_nonneg_left h hs).trans_eq (mul_one _)
  have h1 := le_max_left (s^2*(1-x^2)) (s^2*(1-z^2))
  have h2 := le_max_right (s^2*(1-x^2)) (s^2*(1-z^2))
  nlinarith

theorem four_deficit (s d : ℝ) (h : s^2/2 ≤ 16*d) :
    s^2/32 ≤ d := by linarith

theorem finite_carry_telescoping (x : ℕ → ℝ) (n : ℕ) :
    ∑ k ∈ Finset.range n, (x (k+1)-x k) = x n-x 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ih]
    ring

theorem inner_box_transfer (p q d c : ℝ)
    (hp : 0 < p) (hq : 0 < q)
    (hd : c ≤ d/p) : c*p/q ≤ d/q := by
  have h1 : c*p ≤ d := (le_div_iff₀ hp).mp hd
  exact div_le_div_of_nonneg_right h1 (le_of_lt hq)

#print axioms bloch_gap
#print axioms four_deficit
#print axioms finite_carry_telescoping
#print axioms inner_box_transfer
end SolLogRankFinite
