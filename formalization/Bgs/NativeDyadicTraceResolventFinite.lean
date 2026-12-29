import Lean

/-! Integer dyadic summation accounting only; no Schatten estimates or
native semiclassical claims are formalized. -/
namespace Bgs.NativeDyadicTraceResolventFinite

def weightedSum : Nat → Nat
 | 0 => 1
 | n+1 => 2 * weightedSum n + 2*n + 3

theorem weightedSumExact (n : Nat) :
    weightedSum n + (2*n+5) = 6*2^n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [weightedSum, Nat.pow_succ]
    omega

theorem weightedSumBound (n : Nat) : weightedSum n ≤ 6*2^n := by
  have h := weightedSumExact n
  omega

end Bgs.NativeDyadicTraceResolventFinite

#print axioms Bgs.NativeDyadicTraceResolventFinite.weightedSumExact
#print axioms Bgs.NativeDyadicTraceResolventFinite.weightedSumBound
