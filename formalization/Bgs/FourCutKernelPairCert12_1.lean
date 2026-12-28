import Bgs.FourCutKernelCore

/-! Staged exact kernel certificate, bounded four-cut pair classification. -/
namespace Bgs.FourCutKernel
set_option maxHeartbeats 150000000
set_option maxRecDepth 1000000
private def pairBlock12_12 : List (List Nat) := [[0,3,6,9],[0,3,6,10],[0,3,6,11],[0,3,7,8],[0,3,7,9],[0,3,7,10],[0,3,7,11],[0,3,8,9]]
private theorem pairBlock12_12_good : pairBlockGood 12 pairBlock12_12 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_12_stats : pairBlockStats 12 pairBlock12_12 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_13 : List (List Nat) := [[0,3,8,10],[0,3,8,11],[0,3,9,10],[0,3,9,11],[0,3,10,11],[0,4,5,6],[0,4,5,7],[0,4,5,8]]
private theorem pairBlock12_13_good : pairBlockGood 12 pairBlock12_13 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_13_stats : pairBlockStats 12 pairBlock12_13 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_14 : List (List Nat) := [[0,4,5,9],[0,4,5,10],[0,4,5,11],[0,4,6,7],[0,4,6,8],[0,4,6,9],[0,4,6,10],[0,4,6,11]]
private theorem pairBlock12_14_good : pairBlockGood 12 pairBlock12_14 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_14_stats : pairBlockStats 12 pairBlock12_14 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_15 : List (List Nat) := [[0,4,7,8],[0,4,7,9],[0,4,7,10],[0,4,7,11],[0,4,8,9],[0,4,8,10],[0,4,8,11],[0,4,9,10]]
private theorem pairBlock12_15_good : pairBlockGood 12 pairBlock12_15 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_15_stats : pairBlockStats 12 pairBlock12_15 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_16 : List (List Nat) := [[0,4,9,11],[0,4,10,11],[0,5,6,7],[0,5,6,8],[0,5,6,9],[0,5,6,10],[0,5,6,11],[0,5,7,8]]
private theorem pairBlock12_16_good : pairBlockGood 12 pairBlock12_16 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_16_stats : pairBlockStats 12 pairBlock12_16 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_17 : List (List Nat) := [[0,5,7,9],[0,5,7,10],[0,5,7,11],[0,5,8,9],[0,5,8,10],[0,5,8,11],[0,5,9,10],[0,5,9,11]]
private theorem pairBlock12_17_good : pairBlockGood 12 pairBlock12_17 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_17_stats : pairBlockStats 12 pairBlock12_17 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_18 : List (List Nat) := [[0,5,10,11],[0,6,7,8],[0,6,7,9],[0,6,7,10],[0,6,7,11],[0,6,8,9],[0,6,8,10],[0,6,8,11]]
private theorem pairBlock12_18_good : pairBlockGood 12 pairBlock12_18 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_18_stats : pairBlockStats 12 pairBlock12_18 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_19 : List (List Nat) := [[0,6,9,10],[0,6,9,11],[0,6,10,11],[0,7,8,9],[0,7,8,10],[0,7,8,11],[0,7,9,10],[0,7,9,11]]
private theorem pairBlock12_19_good : pairBlockGood 12 pairBlock12_19 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_19_stats : pairBlockStats 12 pairBlock12_19 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_20 : List (List Nat) := [[0,7,10,11],[0,8,9,10],[0,8,9,11],[0,8,10,11],[0,9,10,11],[1,2,3,4],[1,2,3,5],[1,2,3,6]]
private theorem pairBlock12_20_good : pairBlockGood 12 pairBlock12_20 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_20_stats : pairBlockStats 12 pairBlock12_20 = ⟨24,28,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_21 : List (List Nat) := [[1,2,3,7],[1,2,3,8],[1,2,3,9],[1,2,3,10],[1,2,3,11],[1,2,4,5],[1,2,4,6],[1,2,4,7]]
private theorem pairBlock12_21_good : pairBlockGood 12 pairBlock12_21 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_21_stats : pairBlockStats 12 pairBlock12_21 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_22 : List (List Nat) := [[1,2,4,8],[1,2,4,9],[1,2,4,10],[1,2,4,11],[1,2,5,6],[1,2,5,7],[1,2,5,8],[1,2,5,9]]
private theorem pairBlock12_22_good : pairBlockGood 12 pairBlock12_22 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_22_stats : pairBlockStats 12 pairBlock12_22 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_23 : List (List Nat) := [[1,2,5,10],[1,2,5,11],[1,2,6,7],[1,2,6,8],[1,2,6,9],[1,2,6,10],[1,2,6,11],[1,2,7,8]]
private theorem pairBlock12_23_good : pairBlockGood 12 pairBlock12_23 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_23_stats : pairBlockStats 12 pairBlock12_23 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
def pairGroup12_1 : List (List Nat) :=
  pairBlock12_12 ++
  pairBlock12_13 ++
  pairBlock12_14 ++
  pairBlock12_15 ++
  pairBlock12_16 ++
  pairBlock12_17 ++
  pairBlock12_18 ++
  pairBlock12_19 ++
  pairBlock12_20 ++
  pairBlock12_21 ++
  pairBlock12_22 ++
  pairBlock12_23
theorem pairGroup12_1_good : pairBlockGood 12 pairGroup12_1 = true := by
  unfold pairGroup12_1
  simp only [Bool.and_true,pairBlockGood_append,pairBlock12_12_good,pairBlock12_13_good,pairBlock12_14_good,pairBlock12_15_good,pairBlock12_16_good,pairBlock12_17_good,pairBlock12_18_good,pairBlock12_19_good,pairBlock12_20_good,pairBlock12_21_good,pairBlock12_22_good,pairBlock12_23_good]
theorem pairGroup12_1_stats : pairBlockStats 12 pairGroup12_1 = ⟨288,28,true⟩ := by
  unfold pairGroup12_1
  simp only [pairBlockStats_append,pairBlock12_12_stats,pairBlock12_13_stats,pairBlock12_14_stats,pairBlock12_15_stats,pairBlock12_16_stats,pairBlock12_17_stats,pairBlock12_18_stats,pairBlock12_19_stats,pairBlock12_20_stats,pairBlock12_21_stats,pairBlock12_22_stats,pairBlock12_23_stats]
  rfl

#print axioms pairGroup12_1_good
#print axioms pairGroup12_1_stats
end Bgs.FourCutKernel
