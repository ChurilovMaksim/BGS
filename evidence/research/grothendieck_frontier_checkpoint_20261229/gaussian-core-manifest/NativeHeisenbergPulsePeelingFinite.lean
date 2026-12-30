import Lean

/-! Scoped finite kernels for BGS pulse concentration peeling. No analytic
Gaussian limit, nonresonance, Haar comparison, or Sine₂ law is formalized. -/
namespace Bgs.NativeHeisenbergPulsePeelingFinite

/-- Count integer radii lying between the two bin-center distances. -/
def prefixCuts (a b n : Nat) : Nat :=
  ((List.range n).filter (fun i => decide (a ≤ i ∧ i < b))).length

theorem prefixCuts_formula (a b n : Nat) :
    prefixCuts a b n = min b n - min a n := by
  induction n with
  | zero => simp [prefixCuts]
  | succ n ih =>
    unfold prefixCuts at *
    rw [List.range_succ, List.filter_append, List.length_append, ih]
    by_cases h : a ≤ n ∧ n < b
    · simp [h]; omega
    · simp [h]; omega

/-- Shift the discrete interval [D,2D] to [0,D]. -/
theorem radius_cut_bound (a b D : Nat) :
    prefixCuts (a-D) (b-D) (D+1) ≤ min (D+1) (b-a) := by
  rw [prefixCuts_formula]; omega

/-- Squared occupancy budget at a single step, without rounding q/h². -/
theorem peel_step (q qnext c H : Nat) (loss : qnext+c*c ≤ q)
    (heavy : q ≤ H*(c*c)) : q+H*qnext ≤ H*q := by
  calc
    q + H*qnext ≤ H*(c*c) + H*qnext := Nat.add_le_add_right heavy _
    _ = H*(qnext+c*c) := by rw [Nat.mul_add, Nat.add_comm (H*qnext)]
    _ ≤ H*q := Nat.mul_le_mul_left H loss

/-- Chain of already proved one-step square-budget losses. -/
inductive Budget (H : Nat) : Nat → List Nat → Prop where
  | stop (q) : Budget H q []
  | next {q q' qs} (drop : q + H*q' ≤ H*q) (tail : Budget H q' qs) :
      Budget H q (q :: qs)

theorem sum_budget {H q : Nat} {qs : List Nat} (hb : Budget H q qs) :
    qs.sum ≤ H*q := by
  induction hb with
  | stop => simp
  | next drop _ ih => simp only [List.sum_cons]; omega

/-- Positive matrix sampling: a single truncated linear majorant for a weighted row. -/
theorem cap_weight (x a s : Rat) (h0 : 0 ≤ a) (h1 : a ≤ 1) :
    a*x ≤ a*s + (if x ≤ s then 0 else x-s) := by
  by_cases h : x ≤ s
  · have hh : x-s ≤ 0 := by grind
    rw [if_pos h]
    have hz := Rat.mul_le_mul_of_nonneg_left h h0
    grind
  · have hh : 0 ≤ x-s := by grind
    have hn : ¬ x-s ≤ 0 := by grind
    rw [if_neg h]
    have hm : 0 ≤ (1-a)*(x-s) := by
      exact Rat.mul_nonneg (by grind) hh
    grind

/-- Exponential fourth cumulant detects any distinguished nonnegative squared eigenvalue. -/
theorem fourth_cumulant_floor (lam2 rest : Rat) (hr : 0 ≤ rest) :
    6*(lam2*lam2) ≤ 6*(lam2*lam2+rest) := by grind

/-- A fixed number of surviving clusters can dominate a linear-sized bulk. -/
theorem cluster_dominance (m2 n k : Nat) (h : n ≤ m2) :
    n+k*m2 ≤ (k+1)*m2 := by rw [Nat.add_mul, Nat.one_mul]; omega

/-- Finite exact origin union bound for r discarded labels in N cells. -/
theorem origin_hit_bound (hits : List Nat) (a : Nat) (h : ∀u∈hits,u ≤ a) :
    hits.sum ≤ a*hits.length := by
  induction hits with
  | nil => simp
  | cons u us ih =>
    have hu : u ≤ a := h u (by simp)
    have ht : ∀v∈us,v ≤ a := by intro v hv; exact h v (by simp [hv])
    have hi := ih ht
    simp only [List.sum_cons, List.length_cons, Nat.mul_succ]
    omega

#print axioms prefixCuts_formula
#print axioms radius_cut_bound
#print axioms peel_step
#print axioms sum_budget
#print axioms cap_weight
#print axioms fourth_cumulant_floor
#print axioms cluster_dominance
#print axioms origin_hit_bound
end Bgs.NativeHeisenbergPulsePeelingFinite
