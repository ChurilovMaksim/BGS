import Bgs.FourCutKernelCore

/-! Staged exact kernel certificate, bounded four-cut pair classification. -/
namespace Bgs.FourCutKernel
set_option maxHeartbeats 150000000
set_option maxRecDepth 1000000
private def pairBlock11_12 : List (List Nat) := [[0,4,7,10],[0,4,8,9],[0,4,8,10],[0,4,9,10],[0,5,6,7],[0,5,6,8],[0,5,6,9],[0,5,6,10]]
private theorem pairBlock11_12_good : pairBlockGood 11 pairBlock11_12 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_12_stats : pairBlockStats 11 pairBlock11_12 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_13 : List (List Nat) := [[0,5,7,8],[0,5,7,9],[0,5,7,10],[0,5,8,9],[0,5,8,10],[0,5,9,10],[0,6,7,8],[0,6,7,9]]
private theorem pairBlock11_13_good : pairBlockGood 11 pairBlock11_13 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_13_stats : pairBlockStats 11 pairBlock11_13 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_14 : List (List Nat) := [[0,6,7,10],[0,6,8,9],[0,6,8,10],[0,6,9,10],[0,7,8,9],[0,7,8,10],[0,7,9,10],[0,8,9,10]]
private theorem pairBlock11_14_good : pairBlockGood 11 pairBlock11_14 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_14_stats : pairBlockStats 11 pairBlock11_14 = ⟨24,12,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_15 : List (List Nat) := [[1,2,3,4],[1,2,3,5],[1,2,3,6],[1,2,3,7],[1,2,3,8],[1,2,3,9],[1,2,3,10],[1,2,4,5]]
private theorem pairBlock11_15_good : pairBlockGood 11 pairBlock11_15 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_15_stats : pairBlockStats 11 pairBlock11_15 = ⟨24,12,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_16 : List (List Nat) := [[1,2,4,6],[1,2,4,7],[1,2,4,8],[1,2,4,9],[1,2,4,10],[1,2,5,6],[1,2,5,7],[1,2,5,8]]
private theorem pairBlock11_16_good : pairBlockGood 11 pairBlock11_16 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_16_stats : pairBlockStats 11 pairBlock11_16 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_17 : List (List Nat) := [[1,2,5,9],[1,2,5,10],[1,2,6,7],[1,2,6,8],[1,2,6,9],[1,2,6,10],[1,2,7,8],[1,2,7,9]]
private theorem pairBlock11_17_good : pairBlockGood 11 pairBlock11_17 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_17_stats : pairBlockStats 11 pairBlock11_17 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_18 : List (List Nat) := [[1,2,7,10],[1,2,8,9],[1,2,8,10],[1,2,9,10],[1,3,4,5],[1,3,4,6],[1,3,4,7],[1,3,4,8]]
private theorem pairBlock11_18_good : pairBlockGood 11 pairBlock11_18 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_18_stats : pairBlockStats 11 pairBlock11_18 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_19 : List (List Nat) := [[1,3,4,9],[1,3,4,10],[1,3,5,6],[1,3,5,7],[1,3,5,8],[1,3,5,9],[1,3,5,10],[1,3,6,7]]
private theorem pairBlock11_19_good : pairBlockGood 11 pairBlock11_19 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_19_stats : pairBlockStats 11 pairBlock11_19 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_20 : List (List Nat) := [[1,3,6,8],[1,3,6,9],[1,3,6,10],[1,3,7,8],[1,3,7,9],[1,3,7,10],[1,3,8,9],[1,3,8,10]]
private theorem pairBlock11_20_good : pairBlockGood 11 pairBlock11_20 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_20_stats : pairBlockStats 11 pairBlock11_20 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_21 : List (List Nat) := [[1,3,9,10],[1,4,5,6],[1,4,5,7],[1,4,5,8],[1,4,5,9],[1,4,5,10],[1,4,6,7],[1,4,6,8]]
private theorem pairBlock11_21_good : pairBlockGood 11 pairBlock11_21 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_21_stats : pairBlockStats 11 pairBlock11_21 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_22 : List (List Nat) := [[1,4,6,9],[1,4,6,10],[1,4,7,8],[1,4,7,9],[1,4,7,10],[1,4,8,9],[1,4,8,10],[1,4,9,10]]
private theorem pairBlock11_22_good : pairBlockGood 11 pairBlock11_22 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_22_stats : pairBlockStats 11 pairBlock11_22 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_23 : List (List Nat) := [[1,5,6,7],[1,5,6,8],[1,5,6,9],[1,5,6,10],[1,5,7,8],[1,5,7,9],[1,5,7,10],[1,5,8,9]]
private theorem pairBlock11_23_good : pairBlockGood 11 pairBlock11_23 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_23_stats : pairBlockStats 11 pairBlock11_23 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
def pairGroup11_1 : List (List Nat) :=
  pairBlock11_12 ++
  pairBlock11_13 ++
  pairBlock11_14 ++
  pairBlock11_15 ++
  pairBlock11_16 ++
  pairBlock11_17 ++
  pairBlock11_18 ++
  pairBlock11_19 ++
  pairBlock11_20 ++
  pairBlock11_21 ++
  pairBlock11_22 ++
  pairBlock11_23
theorem pairGroup11_1_good : pairBlockGood 11 pairGroup11_1 = true := by
  unfold pairGroup11_1
  simp only [Bool.and_true,pairBlockGood_append,pairBlock11_12_good,pairBlock11_13_good,pairBlock11_14_good,pairBlock11_15_good,pairBlock11_16_good,pairBlock11_17_good,pairBlock11_18_good,pairBlock11_19_good,pairBlock11_20_good,pairBlock11_21_good,pairBlock11_22_good,pairBlock11_23_good]
theorem pairGroup11_1_stats : pairBlockStats 11 pairGroup11_1 = ⟨288,24,true⟩ := by
  unfold pairGroup11_1
  simp only [pairBlockStats_append,pairBlock11_12_stats,pairBlock11_13_stats,pairBlock11_14_stats,pairBlock11_15_stats,pairBlock11_16_stats,pairBlock11_17_stats,pairBlock11_18_stats,pairBlock11_19_stats,pairBlock11_20_stats,pairBlock11_21_stats,pairBlock11_22_stats,pairBlock11_23_stats]
  rfl

#print axioms pairGroup11_1_good
#print axioms pairGroup11_1_stats
end Bgs.FourCutKernel
