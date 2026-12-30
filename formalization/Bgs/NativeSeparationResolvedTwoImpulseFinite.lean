import Lean

/-! Finite algebra of split/join and impulse measurement; no character formula or analytic asymptotic is postulated. -/
namespace Bgs.NativeSeparationResolvedTwoImpulseFinite

/-- The noncommittal two strata: same cycle, different cycles. -/
def splitJoin (n same apart : Nat) : Nat := n*n*same+apart

def marked (n same apart power : Nat) : Nat := n*n*same+apart*power

theorem transpositionElimination (n same apart : Nat) :
  splitJoin n same apart + same = n*n*same+(same+apart) := by
  simp [splitJoin]; omega

theorem centeredSpectralResponse (n same apart power : Nat) :
  marked n same apart power + same*power = n*n*same+(same+apart)*power := by
  simp only [marked,Nat.add_mul]; omega

/-- A list of signed cut increments telescopes without positivity assumptions. -/
def diffSum (f : Nat → Int) (s : Nat) : Nat → Int
  | 0 => 0
  | n+1 => diffSum f s n + (f (s+n)-f (s+(n+1)))

theorem diffSumClosed (f : Nat → Int) (s n : Nat) :
  diffSum f s n = f s - f (s+n) := by
  induction n with
  | zero => simp [diffSum]
  | succ n ih => simp only [diffSum,ih]; omega

theorem twoCut (f : Nat → Int) (h t : Nat) :
  diffSum f 0 h - diffSum f t h = f 0 + f (t+h) - f h - f t := by
  rw [diffSumClosed,diffSumClosed,Nat.zero_add]; omega

end Bgs.NativeSeparationResolvedTwoImpulseFinite
