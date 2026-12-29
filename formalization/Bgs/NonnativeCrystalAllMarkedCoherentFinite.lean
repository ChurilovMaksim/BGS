import Lean

/-! Finite algebraic kernels for the nonnative complete marked-dispersion
obstruction. Haar concentration, Schur--Weyl spanning and the analytic
reservoir/Baire arguments are not formalized by these statements. -/
namespace Bgs.NonnativeCrystalAllMarkedCoherentFinite

/-- The cycle insertion recurrence, with one singleton choice of weight N
and j choices of insertion into existing permutation cycles. -/
theorem cycleInsertion (n j s : Nat) : n*s+j*s=(n+j)*s := by
  rw [Nat.add_mul]

/-- Rank-one endpoint turns one cycle factor N into a unit bound. -/
theorem rankOneCycleWeight (n c : Nat) : n*(n^c)=n^(c+1) := by
  rw [Nat.pow_succ, Nat.mul_comm]

/-- The rising cycle sum appearing in the Gram matrices. -/
def rising (n : Nat) : Nat → Nat
  | 0 => 1
  | j+1 => rising n j * (n+j)

theorem risingTwo (n : Nat) : rising n 2 = n*(n+1) := by
  simp [rising]

theorem risingThree (n : Nat) : rising n 3 = n*(n+1)*(n+2) := by
  simp [rising]

/-- Odd-dimensional two-sublattice construction has one extra label;
its second exceptional sub-Heisenberg frequency is N-1. -/
theorem oddCrystalSecondFrequency (l n : Nat) (hn : n=2*l+1) :
  2*l=n-1 := by omega

/-- Exact-prefix constraints plus the Baire free-coordinate argument
leave enough independent derivative columns after fixing 2J+2 labels. -/
theorem freeCoordinateCount (n j : Nat) (h : 4*j+2<n) :
  2*j+1 ≤ n-(2*j+2) := by omega

end Bgs.NonnativeCrystalAllMarkedCoherentFinite

#print axioms Bgs.NonnativeCrystalAllMarkedCoherentFinite.cycleInsertion
#print axioms Bgs.NonnativeCrystalAllMarkedCoherentFinite.rankOneCycleWeight
#print axioms Bgs.NonnativeCrystalAllMarkedCoherentFinite.risingTwo
#print axioms Bgs.NonnativeCrystalAllMarkedCoherentFinite.risingThree
#print axioms Bgs.NonnativeCrystalAllMarkedCoherentFinite.oddCrystalSecondFrequency
#print axioms Bgs.NonnativeCrystalAllMarkedCoherentFinite.freeCoordinateCount
