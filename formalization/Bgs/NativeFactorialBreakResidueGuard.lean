import Std

/-! Arithmetic of the minimum-break residue projections.
This file does not formalize the incidence estimates or the analytic limit. -/
namespace Bgs.NativeFactorialBreakResidueGuard

def rank (n2 n3 n4 n5 : Nat) : Nat := 2*n2 + 3*n3 + 4*n4 + 5*n5
def defect (_n2 n3 n4 n5 : Nat) : Nat := n3 + 2*n4 + 3*n5

/-- Each permutation cycle contributes two more labels than its defect. -/
theorem rank_eq_defect_plus_twice_cycles (n2 n3 n4 n5 : Nat) :
    rank n2 n3 n4 n5 = defect n2 n3 n4 n5 + 2*(n2+n3+n4+n5) := by
  simp only [rank, defect]
  omega

/-- Reflection of the mark in the integral keeps exactly the
number-of-labels residue matching the negative defect. -/
theorem break_residue_iff_even_evenLengthCycles (n2 n3 n4 n5 : Nat) :
    (rank n2 n3 n4 n5 + defect n2 n3 n4 n5) % 4 = 0 ↔
      (n2+n4) % 2 = 0 := by
  simp only [rank, defect]
  omega

/-- In a dimer/trimer profile, the same condition is exactly even dimers. -/
theorem dimerTrimer_residue (n2 n3 : Nat) :
    (rank n2 n3 0 0 + n3) % 4 = 0 ↔ n2 % 2 = 0 := by
  simp only [rank]
  omega

end Bgs.NativeFactorialBreakResidueGuard

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.NativeFactorialBreakResidueGuard.rank_eq_defect_plus_twice_cycles
#print axioms Bgs.NativeFactorialBreakResidueGuard.break_residue_iff_even_evenLengthCycles
#print axioms Bgs.NativeFactorialBreakResidueGuard.dimerTrimer_residue
