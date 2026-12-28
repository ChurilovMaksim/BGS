import Bgs.FourCutKernelCore

/-! Staged exact kernel certificate, bounded four-cut pair classification. -/
namespace Bgs.FourCutKernel
set_option maxHeartbeats 150000000
set_option maxRecDepth 1000000
private def pairBlock12_60 : List (List Nat) := [[6,7,8,9],[6,7,8,10],[6,7,8,11],[6,7,9,10],[6,7,9,11],[6,7,10,11],[6,8,9,10],[6,8,9,11]]
private theorem pairBlock12_60_good : pairBlockGood 12 pairBlock12_60 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_60_stats : pairBlockStats 12 pairBlock12_60 = ⟨24,14,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_61 : List (List Nat) := [[6,8,10,11],[6,9,10,11],[7,8,9,10],[7,8,9,11],[7,8,10,11],[7,9,10,11],[8,9,10,11]]
private theorem pairBlock12_61_good : pairBlockGood 12 pairBlock12_61 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_61_stats : pairBlockStats 12 pairBlock12_61 = ⟨21,28,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
def pairGroup12_5 : List (List Nat) :=
  pairBlock12_60 ++
  pairBlock12_61
theorem pairGroup12_5_good : pairBlockGood 12 pairGroup12_5 = true := by
  unfold pairGroup12_5
  simp only [Bool.and_true,pairBlockGood_append,pairBlock12_60_good,pairBlock12_61_good]
theorem pairGroup12_5_stats : pairBlockStats 12 pairGroup12_5 = ⟨45,42,true⟩ := by
  unfold pairGroup12_5
  simp only [pairBlockStats_append,pairBlock12_60_stats,pairBlock12_61_stats]
  rfl

#print axioms pairGroup12_5_good
#print axioms pairGroup12_5_stats
end Bgs.FourCutKernel
