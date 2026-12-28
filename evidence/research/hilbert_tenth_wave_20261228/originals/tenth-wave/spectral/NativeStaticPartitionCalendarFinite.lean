import Lean

/-! Scoped exact scalar/Nat kernels for the fully-collided native static calendar.
The tensor isometry, graph decomposition, static Schur and asymptotic analytic
assertions remain mathematical arguments in the companion note. -/
namespace Bgs.NativeStaticPartitionCalendarFinite

/-- Diagonal overlap of two stochastic columns: one capped column suffices. -/
theorem columnOverlapCap (xs : List (Rat × Rat)) (p : Rat)
    (h : ∀ a ∈ xs, a.1 ≤ p ∧ 0 ≤ a.2) :
    (xs.map (fun a => a.1*a.2)).sum ≤ p*(xs.map Prod.snd).sum := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have ha := h a (by simp)
    have ht : ∀ a ∈ xs, a.1 ≤ p ∧ 0 ≤ a.2 := by
      intro b hb
      exact h b (by simp [hb])
    have hi := ih ht
    have hl := Rat.mul_le_mul_of_nonneg_right ha.1 ha.2
    simp [List.map_cons, List.sum_cons]
    grind

theorem listNonneg (xs : List Rat) (h : ∀ a ∈ xs, 0 ≤ a) : 0 ≤ xs.sum := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have ha := h a (by simp)
    have ht : ∀ b ∈ xs, 0 ≤ b := by
      intro b hb
      exact h b (by simp [hb])
    have hs := ih ht
    simp [List.sum_cons]
    grind

/-- Elementary row norm monotonicity on taking a supremum over an endpoint:
any chosen squared entry is dominated by the sum of all nonnegative squares. -/
theorem listChosenCap (xs : List Rat) (x : Rat) (hx : x ∈ xs)
    (hn : ∀ a ∈ xs, 0 ≤ a) : x ≤ xs.sum := by
  induction xs with
  | nil => simp at hx
  | cons a xs ih =>
    have ha := hn a (by simp)
    have ht : ∀ a ∈ xs, 0 ≤ a := by
      intro b hb
      exact hn b (by simp [hb])
    have htSum := listNonneg xs ht
    simp at hx
    rw [List.sum_cons]
    rcases hx with hEq | hMem
    · rw [hEq]; grind
    · have htail := ih hMem ht
      grind

/-- A class of at least three has an extra pointwise cap, clearing squares. -/
theorem extraMultiplicity (x p : Rat) (hx : 0 ≤ x) (hxp : x ≤ p) :
    x*x*x ≤ p*(x*x) := by
  have h := Rat.mul_le_mul_of_nonneg_right hxp (Rat.mul_nonneg hx hx)
  grind

/-- Compression of a true two-step contraction: scalar margin used after
Pythagoras and triangle inequality. Here t is the leakage norm bound. -/
theorem compressionMargin (gamma eta t : Rat)
    (h : eta+t < 1-gamma) : gamma < 1-eta-t := by grind

/-- A length-l constant run in an open calendar loses at most two dates
when its internal edges are grouped into pairs. -/
theorem runPairs (l : Nat) : l ≤ 2*((l-1)/2)+2 := by omega

/-- Summing over any list of nonbalanced run lengths gives the bound used
for fixed or growing numbers of changes. -/
theorem runListPairs (runs : List Nat) :
    runs.sum ≤ 2*(runs.map (fun l => (l-1)/2)).sum+2*runs.length := by
  induction runs with
  | nil => simp
  | cons l runs ih =>
    have h := runPairs l
    simp [List.sum_cons]
    omega

#print axioms columnOverlapCap
#print axioms listChosenCap
#print axioms extraMultiplicity
#print axioms compressionMargin
#print axioms runPairs
#print axioms runListPairs
end Bgs.NativeStaticPartitionCalendarFinite
