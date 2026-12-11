import Lean.Elab.Tactic.Omega

namespace Bgs.NativeDisjointRenewal

/-- Exceptional pure and mixed vertex load compared to incidence deficit. -/
theorem exceptional_load (r : Nat) :
    (2≤r → r≤3*(r-1)) ∧ (3≤r → r≤3*(r-2)) := by omega

/-- After exact contraction of singletons and an induced matching, the
six-outer/one-common-unitary removal saves the displayed doubled power. -/
theorem unitary_strip (k b D nu : Int) :
    2*(k+b-2*nu) - (2*k+D-7*nu) - 4*nu = 2*b-D-nu := by omega

/-- All exceptional blocks have at least two slots; harmless exponents
cannot erase the half-power per unitary pairing. -/
theorem rank_gain (b D nu : Int) (h : 2*b≤D) :
    2*b-D-nu≤-nu := by omega

/-- Greedy induced conflict packing plus the exceptional arc budget. -/
theorem entropy (E d nu : Nat) (h : d≤16*nu+3*E) :
    d≤19*max E nu ∧ 6*E+d≤25*max E nu := by omega

/-- A genuinely discarded diagram has positive rank, even when no
positive and negative orders can be compared. -/
theorem positive_rank (E nu d : Nat) (h : d≤16*nu+3*E)
    (cut : 0<E ∨ 0<d) : 1≤max E nu := by omega

end Bgs.NativeDisjointRenewal

#print axioms Bgs.NativeDisjointRenewal.exceptional_load
#print axioms Bgs.NativeDisjointRenewal.unitary_strip
#print axioms Bgs.NativeDisjointRenewal.rank_gain
#print axioms Bgs.NativeDisjointRenewal.entropy
#print axioms Bgs.NativeDisjointRenewal.positive_rank
