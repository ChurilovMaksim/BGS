import Bgs.FourCutKernelCore

/-! Staged exact kernel certificate, bounded four-cut pair classification. -/
namespace Bgs.FourCutKernel
set_option maxHeartbeats 150000000
set_option maxRecDepth 1000000
private def pairBlock10_0 : List (List Nat) := [[0,1,2,3],[0,1,2,4],[0,1,2,5],[0,1,2,6],[0,1,2,7],[0,1,2,8],[0,1,2,9],[0,1,3,4]]
private theorem pairBlock10_0_good : pairBlockGood 10 pairBlock10_0 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_0_stats : pairBlockStats 10 pairBlock10_0 = ⟨24,20,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_1 : List (List Nat) := [[0,1,3,5],[0,1,3,6],[0,1,3,7],[0,1,3,8],[0,1,3,9],[0,1,4,5],[0,1,4,6],[0,1,4,7]]
private theorem pairBlock10_1_good : pairBlockGood 10 pairBlock10_1 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_1_stats : pairBlockStats 10 pairBlock10_1 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_2 : List (List Nat) := [[0,1,4,8],[0,1,4,9],[0,1,5,6],[0,1,5,7],[0,1,5,8],[0,1,5,9],[0,1,6,7],[0,1,6,8]]
private theorem pairBlock10_2_good : pairBlockGood 10 pairBlock10_2 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_2_stats : pairBlockStats 10 pairBlock10_2 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_3 : List (List Nat) := [[0,1,6,9],[0,1,7,8],[0,1,7,9],[0,1,8,9],[0,2,3,4],[0,2,3,5],[0,2,3,6],[0,2,3,7]]
private theorem pairBlock10_3_good : pairBlockGood 10 pairBlock10_3 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_3_stats : pairBlockStats 10 pairBlock10_3 = ⟨24,10,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_4 : List (List Nat) := [[0,2,3,8],[0,2,3,9],[0,2,4,5],[0,2,4,6],[0,2,4,7],[0,2,4,8],[0,2,4,9],[0,2,5,6]]
private theorem pairBlock10_4_good : pairBlockGood 10 pairBlock10_4 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_4_stats : pairBlockStats 10 pairBlock10_4 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_5 : List (List Nat) := [[0,2,5,7],[0,2,5,8],[0,2,5,9],[0,2,6,7],[0,2,6,8],[0,2,6,9],[0,2,7,8],[0,2,7,9]]
private theorem pairBlock10_5_good : pairBlockGood 10 pairBlock10_5 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_5_stats : pairBlockStats 10 pairBlock10_5 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_6 : List (List Nat) := [[0,2,8,9],[0,3,4,5],[0,3,4,6],[0,3,4,7],[0,3,4,8],[0,3,4,9],[0,3,5,6],[0,3,5,7]]
private theorem pairBlock10_6_good : pairBlockGood 10 pairBlock10_6 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_6_stats : pairBlockStats 10 pairBlock10_6 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_7 : List (List Nat) := [[0,3,5,8],[0,3,5,9],[0,3,6,7],[0,3,6,8],[0,3,6,9],[0,3,7,8],[0,3,7,9],[0,3,8,9]]
private theorem pairBlock10_7_good : pairBlockGood 10 pairBlock10_7 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_7_stats : pairBlockStats 10 pairBlock10_7 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_8 : List (List Nat) := [[0,4,5,6],[0,4,5,7],[0,4,5,8],[0,4,5,9],[0,4,6,7],[0,4,6,8],[0,4,6,9],[0,4,7,8]]
private theorem pairBlock10_8_good : pairBlockGood 10 pairBlock10_8 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_8_stats : pairBlockStats 10 pairBlock10_8 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_9 : List (List Nat) := [[0,4,7,9],[0,4,8,9],[0,5,6,7],[0,5,6,8],[0,5,6,9],[0,5,7,8],[0,5,7,9],[0,5,8,9]]
private theorem pairBlock10_9_good : pairBlockGood 10 pairBlock10_9 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_9_stats : pairBlockStats 10 pairBlock10_9 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_10 : List (List Nat) := [[0,6,7,8],[0,6,7,9],[0,6,8,9],[0,7,8,9],[1,2,3,4],[1,2,3,5],[1,2,3,6],[1,2,3,7]]
private theorem pairBlock10_10_good : pairBlockGood 10 pairBlock10_10 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_10_stats : pairBlockStats 10 pairBlock10_10 = ⟨24,20,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_11 : List (List Nat) := [[1,2,3,8],[1,2,3,9],[1,2,4,5],[1,2,4,6],[1,2,4,7],[1,2,4,8],[1,2,4,9],[1,2,5,6]]
private theorem pairBlock10_11_good : pairBlockGood 10 pairBlock10_11 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_11_stats : pairBlockStats 10 pairBlock10_11 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
def pairGroup10_0 : List (List Nat) :=
  pairBlock10_0 ++
  pairBlock10_1 ++
  pairBlock10_2 ++
  pairBlock10_3 ++
  pairBlock10_4 ++
  pairBlock10_5 ++
  pairBlock10_6 ++
  pairBlock10_7 ++
  pairBlock10_8 ++
  pairBlock10_9 ++
  pairBlock10_10 ++
  pairBlock10_11
theorem pairGroup10_0_good : pairBlockGood 10 pairGroup10_0 = true := by
  unfold pairGroup10_0
  simp only [Bool.and_true,pairBlockGood_append,pairBlock10_0_good,pairBlock10_1_good,pairBlock10_2_good,pairBlock10_3_good,pairBlock10_4_good,pairBlock10_5_good,pairBlock10_6_good,pairBlock10_7_good,pairBlock10_8_good,pairBlock10_9_good,pairBlock10_10_good,pairBlock10_11_good]
theorem pairGroup10_0_stats : pairBlockStats 10 pairGroup10_0 = ⟨288,50,true⟩ := by
  unfold pairGroup10_0
  simp only [pairBlockStats_append,pairBlock10_0_stats,pairBlock10_1_stats,pairBlock10_2_stats,pairBlock10_3_stats,pairBlock10_4_stats,pairBlock10_5_stats,pairBlock10_6_stats,pairBlock10_7_stats,pairBlock10_8_stats,pairBlock10_9_stats,pairBlock10_10_stats,pairBlock10_11_stats]
  rfl

#print axioms pairGroup10_0_good
#print axioms pairGroup10_0_stats
end Bgs.FourCutKernel
