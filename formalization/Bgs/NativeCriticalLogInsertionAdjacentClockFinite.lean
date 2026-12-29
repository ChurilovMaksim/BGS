import Lean

/-! Finite clock and interval arithmetic, plus the integer critical-scale
bracketing. The physical geometry, action rectangle and weighted asymptotic
are analytic, not formalized here. -/
namespace Bgs.NativeCriticalLogInsertionAdjacentClockFinite

theorem earlierSourceOverlap (d l e : Nat) (he : 2*e ≤ d+l)
    (hl : l < d) : e < d := by omega

theorem properPeriodSourceLength (d l e : Nat) (he : 2*e ≤ d+l)
    (hl : l < d) : d-l ≤ 2*(d-e) := by omega

theorem overlapShift (v l : Int) (hoverlap : v < l) :
    0 < l-v := by omega

theorem adjacentRootMultiplicity (m : Nat) (hm : 0 < m) :
    0 < m*(m+1) := by
  exact Nat.mul_pos hm (by omega)

theorem criticalScaleBracket (N L q b : Nat) (hq : 0 < q)
    (h1 : N ≤ L) (h2 : L < q*N) :
    N*q^b ≤ L*q^b ∧ L*q^b < (q*N)*q^b := by
  constructor
  · exact Nat.mul_le_mul_right (q^b) h1
  · exact Nat.mul_lt_mul_of_pos_right h2 (Nat.pow_pos hq)

end Bgs.NativeCriticalLogInsertionAdjacentClockFinite
#print axioms Bgs.NativeCriticalLogInsertionAdjacentClockFinite.properPeriodSourceLength
#print axioms Bgs.NativeCriticalLogInsertionAdjacentClockFinite.adjacentRootMultiplicity
