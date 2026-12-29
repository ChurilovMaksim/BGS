import Lean

/-! Newly reconstructed finite arithmetic; this is not the lost author file.
Separator geometry of two adjacent gaps at one dyadic stage, composed collar
radii, and bit-color contradiction. The local coloring theorem is analytic. -/
namespace NativeRecoveredDyadicMarkerBudgetFinite

theorem skip_neighbor (s a b t : Nat) (ha : s ≤ a) (hb : s ≤ b) (ht : t ≤ 2*s) :
    ¬ a+b<t := by omega

theorem immediate_pair_bit {α : Type} (own pred : α) (diff : own ≠ pred) :
    ¬ pred=own := fun eq => diff eq.symm

def dyadicCost : Nat → Nat
 | 0 => 0
 | k+1 => dyadicCost k + 2^(k+1)

theorem exact_reach (k : Nat) : dyadicCost k + 2 = 2*2^k := by
  induction k with
  | zero => decide
  | succ k ih =>
    simp only [dyadicCost, Nat.pow_succ]
    omega

theorem capped_last_stage (before R s t : Nat)
    (hb : before + 2 ≤ 2*s) (ht : t ≤ 2*s) (hR : s ≤ R) :
    before + t ≤ 4*R := by omega

end NativeRecoveredDyadicMarkerBudgetFinite
