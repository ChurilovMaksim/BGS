import Std
/-! Finite pair-count and equality-pattern monotonicity kernels for the
TRACE2063 interlaced pair-only companion. No analytic gap theorem is formalized. -/
namespace Bgs.NativeInterlacedPairOnlyFinite

def repeated (n : Nat) : Nat := if 2 ≤ n then n else 0

/-- Adding another class cannot make already repeated records cease
to be repeated. -/
theorem mergeMonotone (a b : Nat) :
    repeated a + repeated b ≤ repeated (a+b) := by
  unfold repeated
  split <;> split <;> split <;> omega

/-- A fixed two-tape estimate on disjoint pairs covers at least one third
of the number of repeated entries, including doubletons. -/
theorem pairsPayRepeated (r : Nat) : repeated r ≤ 3*(r/2) := by
  unfold repeated
  split <;> omega

/-- Summing the pair budget through arbitrary class sizes gives the
aggregate repeated-record budget. -/
theorem fullPairBudget (sizes : List Nat) :
    (sizes.map repeated).sum ≤ 3 * (sizes.map (fun x => x/2)).sum := by
  induction sizes with
  | nil => decide
  | cons r rs ih =>
      have hr := pairsPayRepeated r
      simp only [List.map_cons, List.sum_cons]
      omega

end Bgs.NativeInterlacedPairOnlyFinite
#print axioms Bgs.NativeInterlacedPairOnlyFinite.mergeMonotone
#print axioms Bgs.NativeInterlacedPairOnlyFinite.pairsPayRepeated
#print axioms Bgs.NativeInterlacedPairOnlyFinite.fullPairBudget
