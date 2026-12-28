import Lean

/-! Exact arithmetic of the bare resonant clocks in TRACE-1884 §4.
The circular count matching, sine count variance asymptotic, and weak limit
argument are mathematical proofs in the companion document, not Lean claims. -/
namespace Bgs.ResonantBareCountFinite

def fine (j : Nat) : Nat :=
  match j with
  | 0 => 8
  | j+1 => 41*fine j+8

theorem fineCount (j : Nat) : 5*fine j+1 = 41^(j+1) := by
  induction j with
  | zero => decide
  | succ j ih =>
    rw [fine, Nat.pow_succ]
    omega

/-- K is the coarse nonnegative integer count; the centered residual is K−1/5. -/
theorem absK (K : Nat) :
    (((5*(K:Int)-1).natAbs:Nat):Int) = 5*(K:Int)-1+2*(if K=0 then 1 else 0) := by
  cases K with
  | zero => decide
  | succ K =>
    have hn : 0 ≤ (5: Int)*((K+1:Nat):Int)-1 := by omega
    rw [Int.natAbs_of_nonneg hn]
    simp

/-- Given mean K=1/5 and mass at zero forty forty-firsts, the residual L1
moment is (2/5)·(40/41)=16/41. -/
theorem residualMoment (m p0 : Rat) (hm : m=1/5) (hp : p0=40/41) :
    m-1/5+(2/5)*p0=16/41 := by grind

#print axioms fineCount
#print axioms absK
#print axioms residualMoment
end Bgs.ResonantBareCountFinite
