import Bgs.FourCutKernelCore

/-! Staged exact kernel certificate, bounded four-cut pair classification. -/
namespace Bgs.FourCutKernel
set_option maxHeartbeats 150000000
set_option maxRecDepth 1000000
private def pairBlock9_12 : List (List Nat) := [[2,3,5,7],[2,3,5,8],[2,3,6,7],[2,3,6,8],[2,3,7,8],[2,4,5,6],[2,4,5,7],[2,4,5,8]]
private theorem pairBlock9_12_good : pairBlockGood 9 pairBlock9_12 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock9_12_stats : pairBlockStats 9 pairBlock9_12 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock9_13 : List (List Nat) := [[2,4,6,7],[2,4,6,8],[2,4,7,8],[2,5,6,7],[2,5,6,8],[2,5,7,8],[2,6,7,8],[3,4,5,6]]
private theorem pairBlock9_13_good : pairBlockGood 9 pairBlock9_13 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock9_13_stats : pairBlockStats 9 pairBlock9_13 = ⟨24,8,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock9_14 : List (List Nat) := [[3,4,5,7],[3,4,5,8],[3,4,6,7],[3,4,6,8],[3,4,7,8],[3,5,6,7],[3,5,6,8],[3,5,7,8]]
private theorem pairBlock9_14_good : pairBlockGood 9 pairBlock9_14 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock9_14_stats : pairBlockStats 9 pairBlock9_14 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock9_15 : List (List Nat) := [[3,6,7,8],[4,5,6,7],[4,5,6,8],[4,5,7,8],[4,6,7,8],[5,6,7,8]]
private theorem pairBlock9_15_good : pairBlockGood 9 pairBlock9_15 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock9_15_stats : pairBlockStats 9 pairBlock9_15 = ⟨18,16,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
def pairGroup9_1 : List (List Nat) :=
  pairBlock9_12 ++
  pairBlock9_13 ++
  pairBlock9_14 ++
  pairBlock9_15
theorem pairGroup9_1_good : pairBlockGood 9 pairGroup9_1 = true := by
  unfold pairGroup9_1
  simp only [Bool.and_true,pairBlockGood_append,pairBlock9_12_good,pairBlock9_13_good,pairBlock9_14_good,pairBlock9_15_good]
theorem pairGroup9_1_stats : pairBlockStats 9 pairGroup9_1 = ⟨90,24,true⟩ := by
  unfold pairGroup9_1
  simp only [pairBlockStats_append,pairBlock9_12_stats,pairBlock9_13_stats,pairBlock9_14_stats,pairBlock9_15_stats]
  rfl

#print axioms pairGroup9_1_good
#print axioms pairGroup9_1_stats
end Bgs.FourCutKernel
