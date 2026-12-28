import Std
/-! Finite scalar/group-word kernels only, not a formalization of the analytic strip gap. -/
namespace Bgs.NativeExplicitStretchedLogAlphabetFilteredGrowingEchoFinite

/-- Calibrated stripe-amplitude ratio between two consecutive echo orders,
with all powers and denominators cleared. -/
theorem calibrationRatio (N a K j : Nat) :
    K * (N * a^(j+1)) * K^j = a * (N * a^j) * K^(j+1) := by
  simp only [Nat.pow_succ]
  ac_rfl

/-- The two desired residues do not overlap in the odd large alphabet. -/
theorem filterClassDisjoint (K q x : Int) (_hq : 0 < 2*q) (hK : 2*q < K)
    (hp : x % K = q) (hm : x % K = K-q) : False := by omega

/-- Exact opposite phases on the two signed slices. -/
theorem signedPhaseOpposite (q : Int) : (-q)*(-q) = q*q := by grind

/-- At each recursive commutator the abelian character cancels regardless
of the observation power. -/
theorem commutatorCharge (a b : Int) : a+b-a-b=0 := by omega

/-- Group-word length doubles with a fixed two-letter overhead. -/
theorem wordLengthRecurrence (l l' : Nat) (h : l'=2*l+2) :
    l'+2=2*(l+2) := by omega

/-- Four additional powers of the polynomial analytic budget absorb one step. -/
theorem stripBudgetStep (A j : Nat) :
    A^(4*(j+1))=A^(4*j)*A^4 := by
  rw [Nat.mul_add, Nat.mul_one, Nat.pow_add]

/-- Product of repeated unitary word letter counts with denominator-cleared
power bookkeeping. -/
theorem twoPowerWordBound (K A J : Nat) :
    K*K*A^(8*J)*2^J = K^2 * A^(8*J) * 2^J := by
  simp [Nat.pow_succ]

end Bgs.NativeExplicitStretchedLogAlphabetFilteredGrowingEchoFinite
#print axioms Bgs.NativeExplicitStretchedLogAlphabetFilteredGrowingEchoFinite.calibrationRatio
#print axioms Bgs.NativeExplicitStretchedLogAlphabetFilteredGrowingEchoFinite.filterClassDisjoint
#print axioms Bgs.NativeExplicitStretchedLogAlphabetFilteredGrowingEchoFinite.signedPhaseOpposite
#print axioms Bgs.NativeExplicitStretchedLogAlphabetFilteredGrowingEchoFinite.commutatorCharge
#print axioms Bgs.NativeExplicitStretchedLogAlphabetFilteredGrowingEchoFinite.wordLengthRecurrence
#print axioms Bgs.NativeExplicitStretchedLogAlphabetFilteredGrowingEchoFinite.stripBudgetStep
#print axioms Bgs.NativeExplicitStretchedLogAlphabetFilteredGrowingEchoFinite.twoPowerWordBound
