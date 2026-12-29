import Lean

/-! Finite oriented cost bookkeeping in the logarithmic discriminant argument.
The real logarithmic kernel and its asymptotic estimates are not formalized. -/
namespace Bgs.GapDiscriminantBudgetFinite

def directedCost (ps : List (Nat × Nat)) : Nat :=
  (ps.map (fun p => p.1+p.2)).sum

theorem orientationPairSum (xs : List Nat) :
    directedCost (xs.map (fun x => (x,x))) = 2*xs.sum := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [directedCost, List.map_cons, List.sum_cons, Nat.mul_add] at *
    omega

theorem rectangleBudget (cost count minCharge : Nat)
    (h : count*minCharge≤cost) (mass cap : Nat) (hcap : mass≤count*cap) :
    mass*minCharge ≤ cost*cap := by
  calc
    mass*minCharge ≤ count*cap*minCharge := Nat.mul_le_mul_right _ hcap
    _ = count*minCharge*cap := by rw [Nat.mul_assoc,Nat.mul_comm cap minCharge,←Nat.mul_assoc]
    _ ≤ cost*cap := Nat.mul_le_mul_right _ h

theorem crossBudget (near far nearCost farCost L W : Nat)
    (hn : near*L≤nearCost*W) (hf : far*L≤farCost*W) :
    (near+far)*L≤(nearCost+farCost)*W := by
  rw [Nat.add_mul,Nat.add_mul]
  omega

end Bgs.GapDiscriminantBudgetFinite
#print axioms Bgs.GapDiscriminantBudgetFinite.orientationPairSum
#print axioms Bgs.GapDiscriminantBudgetFinite.rectangleBudget
#print axioms Bgs.GapDiscriminantBudgetFinite.crossBudget
