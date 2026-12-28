import Lean

/-! Finite algebraic controls for BGS-TRACE-2012.
The eigenvalue trace-ideal inequalities, native decay, spectral gaps and
Poisson limits are not asserted as formally proved in this file. -/
namespace Bgs.BlindIntervalPointwiseRelativeFinite

/-- Cross-multiplied conditional phase estimate; no division by a rare
marginal or by a zero-probability record. -/
theorem conditionalPhaseCross (b r p s : Rat) (hr0 : 0 ≤ r) (hr1 : r ≤ 1)
    (hp : (1-r)*b ≤ p) (hs : s ≤ r*b) :
    (1-r)*s ≤ r*p := by
  have a := Rat.mul_le_mul_of_nonneg_left hs (show 0 ≤ 1-r by grind)
  have c := Rat.mul_le_mul_of_nonneg_left hp hr0
  grind

/-- Arbitrarily many local relative probability comparisons can be
multiplied; no cardinality prefactor is introduced. -/
theorem productComparison (ps : List (Rat × Rat))
    (h : ∀ a ∈ ps, 0 ≤ a.1 ∧ a.1 ≤ a.2) :
    0 ≤ (ps.map (fun a => a.1)).prod ∧
      (ps.map (fun a => a.1)).prod ≤ (ps.map (fun a => a.2)).prod := by
  induction ps with
  | nil => simp <;> decide
  | cons a t ih =>
    have ha := h a (by simp)
    have ht : ∀ z ∈ t, 0 ≤ z.1 ∧ z.1 ≤ z.2 := by
      intro z hz
      exact h z (by simp [hz])
    obtain ⟨ht0, htL⟩ := ih ht
    have hb : 0 ≤ a.2 := by grind
    have H₁ := Rat.mul_le_mul_of_nonneg_right ha.2 ht0
    have H₂ := Rat.mul_le_mul_of_nonneg_left htL hb
    simp only [List.map_cons, List.prod_cons]
    exact ⟨Rat.mul_nonneg ha.1 ht0, by grind⟩

/-- The diagonalized two-sided smoothing bound
sum sigma_j^4 ≤ (max sigma_j²) sum sigma_j², with no rank loss. -/
theorem fourthMomentCap (s : List Rat) (M : Rat)
    (h : ∀ x ∈ s, 0 ≤ x ∧ x ≤ M) :
    (s.map (fun x => x*x)).sum ≤ M*s.sum := by
  induction s with
  | nil => simp
  | cons a t ih =>
    have ha := h a (by simp)
    have ht : ∀ x ∈ t, 0 ≤ x ∧ x ≤ M := by
      intro x hx
      exact h x (by simp [hx])
    have L := ih ht
    have B := Rat.mul_le_mul_of_nonneg_right ha.2 ha.1
    simp only [List.map_cons, List.sum_cons]
    grind

/-- Exact change of the empty/singleton/multiple configuration table
for one realization with at least two hits, in counting l1. -/
theorem singletonTableCost (n : Nat) (hn : 2 ≤ n) :
    (n-1)+n+1 = 2*n := by omega

/-- Multiplicity-charged, not just probability-charged, collision bound. -/
theorem multiHitFactorial (n : Nat) (hn : 2 ≤ n) :
    n ≤ n*(n-1) := by
  have h : 1 ≤ n-1 := by omega
  have hh := Nat.mul_le_mul_left n h
  simpa using hh

/-- Exact numerator of the zero-offset intensity correction to 1/N. -/
theorem zeroLetterRankCorrection (n : Rat) :
    n*(n-1)-(n*n-1) = -(n-1) := by grind

/-- Exact numerator of every nonzero-offset correction to 1/N. -/
theorem otherLetterRankCorrection (n : Rat) :
    n*n-(n*n-1) = 1 := by grind

end Bgs.BlindIntervalPointwiseRelativeFinite

#print axioms Bgs.BlindIntervalPointwiseRelativeFinite.conditionalPhaseCross
#print axioms Bgs.BlindIntervalPointwiseRelativeFinite.productComparison
#print axioms Bgs.BlindIntervalPointwiseRelativeFinite.fourthMomentCap
#print axioms Bgs.BlindIntervalPointwiseRelativeFinite.singletonTableCost
#print axioms Bgs.BlindIntervalPointwiseRelativeFinite.multiHitFactorial
#print axioms Bgs.BlindIntervalPointwiseRelativeFinite.zeroLetterRankCorrection
#print axioms Bgs.BlindIntervalPointwiseRelativeFinite.otherLetterRankCorrection
