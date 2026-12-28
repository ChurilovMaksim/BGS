import Bgs.FourCutKernelCore

/-! Staged exact kernel certificate, bounded four-cut pair classification. -/
namespace Bgs.FourCutKernel
set_option maxHeartbeats 150000000
set_option maxRecDepth 1000000
private def pairBlock10_12 : List (List Nat) := [[1,2,5,7],[1,2,5,8],[1,2,5,9],[1,2,6,7],[1,2,6,8],[1,2,6,9],[1,2,7,8],[1,2,7,9]]
private theorem pairBlock10_12_good : pairBlockGood 10 pairBlock10_12 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_12_stats : pairBlockStats 10 pairBlock10_12 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_13 : List (List Nat) := [[1,2,8,9],[1,3,4,5],[1,3,4,6],[1,3,4,7],[1,3,4,8],[1,3,4,9],[1,3,5,6],[1,3,5,7]]
private theorem pairBlock10_13_good : pairBlockGood 10 pairBlock10_13 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_13_stats : pairBlockStats 10 pairBlock10_13 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_14 : List (List Nat) := [[1,3,5,8],[1,3,5,9],[1,3,6,7],[1,3,6,8],[1,3,6,9],[1,3,7,8],[1,3,7,9],[1,3,8,9]]
private theorem pairBlock10_14_good : pairBlockGood 10 pairBlock10_14 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_14_stats : pairBlockStats 10 pairBlock10_14 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_15 : List (List Nat) := [[1,4,5,6],[1,4,5,7],[1,4,5,8],[1,4,5,9],[1,4,6,7],[1,4,6,8],[1,4,6,9],[1,4,7,8]]
private theorem pairBlock10_15_good : pairBlockGood 10 pairBlock10_15 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_15_stats : pairBlockStats 10 pairBlock10_15 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_16 : List (List Nat) := [[1,4,7,9],[1,4,8,9],[1,5,6,7],[1,5,6,8],[1,5,6,9],[1,5,7,8],[1,5,7,9],[1,5,8,9]]
private theorem pairBlock10_16_good : pairBlockGood 10 pairBlock10_16 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_16_stats : pairBlockStats 10 pairBlock10_16 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_17 : List (List Nat) := [[1,6,7,8],[1,6,7,9],[1,6,8,9],[1,7,8,9],[2,3,4,5],[2,3,4,6],[2,3,4,7],[2,3,4,8]]
private theorem pairBlock10_17_good : pairBlockGood 10 pairBlock10_17 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_17_stats : pairBlockStats 10 pairBlock10_17 = ⟨24,10,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_18 : List (List Nat) := [[2,3,4,9],[2,3,5,6],[2,3,5,7],[2,3,5,8],[2,3,5,9],[2,3,6,7],[2,3,6,8],[2,3,6,9]]
private theorem pairBlock10_18_good : pairBlockGood 10 pairBlock10_18 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_18_stats : pairBlockStats 10 pairBlock10_18 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_19 : List (List Nat) := [[2,3,7,8],[2,3,7,9],[2,3,8,9],[2,4,5,6],[2,4,5,7],[2,4,5,8],[2,4,5,9],[2,4,6,7]]
private theorem pairBlock10_19_good : pairBlockGood 10 pairBlock10_19 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_19_stats : pairBlockStats 10 pairBlock10_19 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_20 : List (List Nat) := [[2,4,6,8],[2,4,6,9],[2,4,7,8],[2,4,7,9],[2,4,8,9],[2,5,6,7],[2,5,6,8],[2,5,6,9]]
private theorem pairBlock10_20_good : pairBlockGood 10 pairBlock10_20 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_20_stats : pairBlockStats 10 pairBlock10_20 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_21 : List (List Nat) := [[2,5,7,8],[2,5,7,9],[2,5,8,9],[2,6,7,8],[2,6,7,9],[2,6,8,9],[2,7,8,9],[3,4,5,6]]
private theorem pairBlock10_21_good : pairBlockGood 10 pairBlock10_21 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_21_stats : pairBlockStats 10 pairBlock10_21 = ⟨24,10,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_22 : List (List Nat) := [[3,4,5,7],[3,4,5,8],[3,4,5,9],[3,4,6,7],[3,4,6,8],[3,4,6,9],[3,4,7,8],[3,4,7,9]]
private theorem pairBlock10_22_good : pairBlockGood 10 pairBlock10_22 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_22_stats : pairBlockStats 10 pairBlock10_22 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_23 : List (List Nat) := [[3,4,8,9],[3,5,6,7],[3,5,6,8],[3,5,6,9],[3,5,7,8],[3,5,7,9],[3,5,8,9],[3,6,7,8]]
private theorem pairBlock10_23_good : pairBlockGood 10 pairBlock10_23 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_23_stats : pairBlockStats 10 pairBlock10_23 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
def pairGroup10_1 : List (List Nat) :=
  pairBlock10_12 ++
  pairBlock10_13 ++
  pairBlock10_14 ++
  pairBlock10_15 ++
  pairBlock10_16 ++
  pairBlock10_17 ++
  pairBlock10_18 ++
  pairBlock10_19 ++
  pairBlock10_20 ++
  pairBlock10_21 ++
  pairBlock10_22 ++
  pairBlock10_23
theorem pairGroup10_1_good : pairBlockGood 10 pairGroup10_1 = true := by
  unfold pairGroup10_1
  simp only [Bool.and_true,pairBlockGood_append,pairBlock10_12_good,pairBlock10_13_good,pairBlock10_14_good,pairBlock10_15_good,pairBlock10_16_good,pairBlock10_17_good,pairBlock10_18_good,pairBlock10_19_good,pairBlock10_20_good,pairBlock10_21_good,pairBlock10_22_good,pairBlock10_23_good]
theorem pairGroup10_1_stats : pairBlockStats 10 pairGroup10_1 = ⟨288,20,true⟩ := by
  unfold pairGroup10_1
  simp only [pairBlockStats_append,pairBlock10_12_stats,pairBlock10_13_stats,pairBlock10_14_stats,pairBlock10_15_stats,pairBlock10_16_stats,pairBlock10_17_stats,pairBlock10_18_stats,pairBlock10_19_stats,pairBlock10_20_stats,pairBlock10_21_stats,pairBlock10_22_stats,pairBlock10_23_stats]
  rfl

#print axioms pairGroup10_1_good
#print axioms pairGroup10_1_stats
end Bgs.FourCutKernel
