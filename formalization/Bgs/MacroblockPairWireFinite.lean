import Std

/-! Exact finite combinatorial constituents of macroblock wire cancellation.
Not a formalization of native W6 Egorov or the analytic matrix norm bound. -/
namespace Bgs.MacroblockPairWireFinite

def pairCount (n : Nat) : Nat := if n = 2 then 1 else 0
def excess (n : Nat) : Nat := n-2
def repeated (n : Nat) : Nat := n-1

theorem repeated_le_twice (n : Nat) :
    repeated n ≤ 2*(pairCount n + excess n) := by
  unfold repeated pairCount excess
  split <;> omega

theorem list_repeated_le_twice (ns : List Nat) :
    (ns.map repeated).sum ≤
      2*((ns.map pairCount).sum + (ns.map excess).sum) := by
  induction ns with
  | nil => simp
  | cons a t ih =>
    have ha := repeated_le_twice a
    simp only [List.map_cons, List.sum_cons]
    omega

theorem one_of_two_costs (R b e : Nat) (h : R ≤ 2*(b+e)) :
    R ≤ 4*b ∨ R ≤ 4*e := by omega

theorem repeat_monotone_coarsening (k oldClasses newClasses : Nat)
    (h : newClasses ≤ oldClasses) : k-oldClasses ≤ k-newClasses := by omega

#print axioms repeated_le_twice
#print axioms list_repeated_le_twice
#print axioms one_of_two_costs
#print axioms repeat_monotone_coarsening
end Bgs.MacroblockPairWireFinite
