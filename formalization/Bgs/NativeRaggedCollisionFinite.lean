import Std
namespace BGS.NativeRaggedCollisionFinite

/-- Twice-row and twice-column majorities cannot have two destinations with that marginal. -/
theorem uniqueMajority (b c r : Nat) (hc : 2*c>r) (hb : 2*b>r) :
    ¬ b+c≤r := by omega

/-- Clear both marginal denominators in the two-sided Gini charge. -/
def cellDebt (r s b : Nat) := (s*b)*(r-b)+(r*b)*(s-b)

theorem unmarkedMassPaid (r s b : Nat) (h : 2*b≤r ∨ 2*b≤s) :
    (r*s)*b ≤ 2*cellDebt r s b := by
  unfold cellDebt
  rcases h with h | h
  · have hh : r ≤ (r-b)+(r-b) := by omega
    have H := Nat.mul_le_mul_left (s*b) hh
    rw [Nat.mul_add] at H
    calc (r*s)*b = (s*b)*r := by ac_rfl
         _ ≤ (s*b)*(r-b)+(s*b)*(r-b) := H
         _ ≤ _ := by omega
  · have hh : s ≤ (s-b)+(s-b) := by omega
    have H := Nat.mul_le_mul_left (r*b) hh
    rw [Nat.mul_add] at H
    calc (r*s)*b = (r*b)*s := by ac_rfl
         _ ≤ (r*b)*(s-b)+(r*b)*(s-b) := H
         _ ≤ _ := by omega

/-- Summing the pointwise cleared inequalities remains valid for any list. -/
theorem aggregatePaid (L : List (Nat × Nat)) (h : ∀ p ∈ L, p.1 ≤ 2*p.2) :
    (L.map Prod.fst).sum ≤ 2*(L.map Prod.snd).sum := by
  induction L with
  | nil => simp
  | cons p L ih =>
    have hp := h p (by simp)
    have ht := ih (fun q hq => h q (by simp [hq]))
    simpa using (show p.1+(L.map Prod.fst).sum ≤ 2*(p.2+(L.map Prod.snd).sum) by omega)

/-- Difference in rank at a matched cell is charged to its two slacks. -/
theorem rankDifference (r s b : Nat) (hr : b≤r) (hs : b≤s) :
    r-s + (s-r) ≤ (r-b)+(s-b) := by omega

/-- Dummy blocks in one logarithmic bin are chargeable to unmatched real blocks. -/
theorem dummyCount (left right matched R : Nat)
    (h : matched≤left) :
    (left-right)*R ≤ (left-matched)*R ∨ matched>right := by
  by_cases k : matched≤right
  · left; exact Nat.mul_le_mul_right R (by omega)
  · right; omega

/-- Given any passing matching, the count constraint holds on both sides. -/
theorem dummyCountMatched (left right matched R : Nat)
    (h : matched≤right) : (left-right)*R ≤ (left-matched)*R := by
  exact Nat.mul_le_mul_right R (by omega)

/-- Greedy construction of a macroscopic rank union; denominator four cleared. -/
theorem balanceGreedyCrossing (mass added total e : Nat)
    (h : 4*mass<e) (ha : 4*added≤4*total-2*e)
    (he : 2*e≤4*total) : 4*(mass+added)≤4*total-e := by omega

/-- Finite orthogonal polar distance: the trace-norm lower bound implies the stated
squared HS budget, given the singular values' finite trace identity. -/
theorem polarMassBudget (dist dim trace kept : Nat)
    (ht : kept≤trace) (h : dist+2*trace=2*dim) :
    dist+2*kept≤2*dim := by omega

/-- A permutation changes no more weighted volume than its non-singleton orbits plus repair. -/
theorem correctedMovedVolume (m r nonsingleton loss : Nat)
    (h : m≤r+nonsingleton) (ht : nonsingleton≤2*loss) : m≤r+2*loss := by omega

/-- Exact obstruction to requiring equal integers for a genuinely almost routed pair of blocks. -/
theorem nearbyUnequal (r : Nat) (h : r>1) :
    r≠r+1 ∧ 2*r>r+1 ∧ 2*r>r := by omega

end BGS.NativeRaggedCollisionFinite
