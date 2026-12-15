import Lean

/-!
Finite guards for the three-chart argument. No measure, spectral
or analytic statement; the graph and visit-gap lists are inputs.
-/
namespace Bgs.NativePinnedThreeChartGuard

/-- An undirected triangle-free graph of nonzero off-diagonal Gram
entries forces the neighbors of each vertex to be pairwise orthogonal. -/
theorem neighborOrthogonality {ι R : Type} [Zero R]
    (edge : ι → ι → Bool) (gram : ι → ι → R)
    (sym : ∀ i j, edge i j = edge j i)
    (support : ∀ i j, edge i j = true ↔ i ≠ j ∧ gram i j ≠ 0)
    (free : ∀ i j k, edge i j = true → edge j k = true → edge k i = true → False)
    {j k l : ι} (hk : edge j k = true) (hl : edge j l = true) (hne : k ≠ l) :
    gram k l = 0 := by
  apply Classical.byContradiction
  intro h
  exact free j k l hk ((support k l).mpr ⟨hne,h⟩) ((sym l j).trans hl)

private theorem gapBudget (b : Nat) (g : List Nat) :
    b * g.length ≤ b * (g.filter (fun x => x ≤ b)).length + g.sum := by
  induction g with
  | nil => simp
  | cons x g ih =>
    by_cases h : x ≤ b <;>
      simp only [List.length_cons, List.filter_cons, decide_eq_true_eq, h, if_true,
        if_false, List.sum_cons, Nat.mul_succ] <;> omega

/-- At threshold ε=1/d with at least L/d visits and span ≤L,
at least L/(2d) gaps have length at most 4d. -/
theorem shortGaps (L d : Nat) (g : List Nat) (span : g.sum ≤ L)
    (visits : L ≤ d * (g.length + 1)) (large : 4*d ≤ L) :
    L ≤ 2*d * (g.filter (fun x => x ≤ 4*d)).length := by
  have hb := gapBudget (4*d) g
  rw [Nat.mul_succ] at visits
  simp only [Nat.mul_assoc] at hb ⊢
  omega

/-- Put a=d·|S|. After selecting a state seen at least L/(2a)
times, one consecutive repetition has distance ≤4a. -/
theorem shortRepetition (L a : Nat) (g : List Nat) (span : g.sum ≤ L)
    (repeats : L ≤ 2*a * (g.length + 1)) (large : 4*a ≤ L) (pos : 0 < L) :
    ∃ x ∈ g, x ≤ 4*a := by
  apply Classical.byContradiction
  intro h
  have hl (xs : List Nat) (hxs : ¬∃ x ∈ xs, x ≤ 4*a) :
      (4*a + 1) * xs.length ≤ xs.sum := by
    induction xs with
    | nil => simp
    | cons x xs ih =>
      have hx : ¬x ≤ 4*a := fun he => hxs ⟨x, by simp, he⟩
      have ht := ih (by rintro ⟨y,hy,he⟩; exact hxs ⟨y, by simp [hy], he⟩)
      rw [List.length_cons, Nat.mul_succ, List.sum_cons]
      omega
  have hb := hl g h
  rw [Nat.mul_succ] at repeats
  rw [Nat.add_mul, Nat.one_mul] at hb
  simp only [Nat.mul_assoc] at repeats hb
  have hn : 1 ≤ g.length := by
    by_cases hz : g.length = 0
    · rw [hz, Nat.mul_zero] at repeats
      omega
    · omega
  have ha := Nat.mul_le_mul_left a hn
  rw [Nat.mul_one] at ha
  omega

end Bgs.NativePinnedThreeChartGuard
