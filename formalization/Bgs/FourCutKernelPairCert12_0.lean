import Bgs.FourCutKernelCore

/-! Staged exact kernel certificate, bounded four-cut pair classification. -/
namespace Bgs.FourCutKernel
set_option maxHeartbeats 150000000
set_option maxRecDepth 1000000
private def pairBlock12_0 : List (List Nat) := [[0,1,2,3],[0,1,2,4],[0,1,2,5],[0,1,2,6],[0,1,2,7],[0,1,2,8],[0,1,2,9],[0,1,2,10]]
private theorem pairBlock12_0_good : pairBlockGood 12 pairBlock12_0 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_0_stats : pairBlockStats 12 pairBlock12_0 = ⟨24,14,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_1 : List (List Nat) := [[0,1,2,11],[0,1,3,4],[0,1,3,5],[0,1,3,6],[0,1,3,7],[0,1,3,8],[0,1,3,9],[0,1,3,10]]
private theorem pairBlock12_1_good : pairBlockGood 12 pairBlock12_1 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_1_stats : pairBlockStats 12 pairBlock12_1 = ⟨24,14,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_2 : List (List Nat) := [[0,1,3,11],[0,1,4,5],[0,1,4,6],[0,1,4,7],[0,1,4,8],[0,1,4,9],[0,1,4,10],[0,1,4,11]]
private theorem pairBlock12_2_good : pairBlockGood 12 pairBlock12_2 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_2_stats : pairBlockStats 12 pairBlock12_2 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_3 : List (List Nat) := [[0,1,5,6],[0,1,5,7],[0,1,5,8],[0,1,5,9],[0,1,5,10],[0,1,5,11],[0,1,6,7],[0,1,6,8]]
private theorem pairBlock12_3_good : pairBlockGood 12 pairBlock12_3 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_3_stats : pairBlockStats 12 pairBlock12_3 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_4 : List (List Nat) := [[0,1,6,9],[0,1,6,10],[0,1,6,11],[0,1,7,8],[0,1,7,9],[0,1,7,10],[0,1,7,11],[0,1,8,9]]
private theorem pairBlock12_4_good : pairBlockGood 12 pairBlock12_4 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_4_stats : pairBlockStats 12 pairBlock12_4 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_5 : List (List Nat) := [[0,1,8,10],[0,1,8,11],[0,1,9,10],[0,1,9,11],[0,1,10,11],[0,2,3,4],[0,2,3,5],[0,2,3,6]]
private theorem pairBlock12_5_good : pairBlockGood 12 pairBlock12_5 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_5_stats : pairBlockStats 12 pairBlock12_5 = ⟨24,14,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_6 : List (List Nat) := [[0,2,3,7],[0,2,3,8],[0,2,3,9],[0,2,3,10],[0,2,3,11],[0,2,4,5],[0,2,4,6],[0,2,4,7]]
private theorem pairBlock12_6_good : pairBlockGood 12 pairBlock12_6 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_6_stats : pairBlockStats 12 pairBlock12_6 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_7 : List (List Nat) := [[0,2,4,8],[0,2,4,9],[0,2,4,10],[0,2,4,11],[0,2,5,6],[0,2,5,7],[0,2,5,8],[0,2,5,9]]
private theorem pairBlock12_7_good : pairBlockGood 12 pairBlock12_7 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_7_stats : pairBlockStats 12 pairBlock12_7 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_8 : List (List Nat) := [[0,2,5,10],[0,2,5,11],[0,2,6,7],[0,2,6,8],[0,2,6,9],[0,2,6,10],[0,2,6,11],[0,2,7,8]]
private theorem pairBlock12_8_good : pairBlockGood 12 pairBlock12_8 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_8_stats : pairBlockStats 12 pairBlock12_8 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_9 : List (List Nat) := [[0,2,7,9],[0,2,7,10],[0,2,7,11],[0,2,8,9],[0,2,8,10],[0,2,8,11],[0,2,9,10],[0,2,9,11]]
private theorem pairBlock12_9_good : pairBlockGood 12 pairBlock12_9 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_9_stats : pairBlockStats 12 pairBlock12_9 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_10 : List (List Nat) := [[0,2,10,11],[0,3,4,5],[0,3,4,6],[0,3,4,7],[0,3,4,8],[0,3,4,9],[0,3,4,10],[0,3,4,11]]
private theorem pairBlock12_10_good : pairBlockGood 12 pairBlock12_10 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_10_stats : pairBlockStats 12 pairBlock12_10 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_11 : List (List Nat) := [[0,3,5,6],[0,3,5,7],[0,3,5,8],[0,3,5,9],[0,3,5,10],[0,3,5,11],[0,3,6,7],[0,3,6,8]]
private theorem pairBlock12_11_good : pairBlockGood 12 pairBlock12_11 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_11_stats : pairBlockStats 12 pairBlock12_11 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
def pairGroup12_0 : List (List Nat) :=
  pairBlock12_0 ++
  pairBlock12_1 ++
  pairBlock12_2 ++
  pairBlock12_3 ++
  pairBlock12_4 ++
  pairBlock12_5 ++
  pairBlock12_6 ++
  pairBlock12_7 ++
  pairBlock12_8 ++
  pairBlock12_9 ++
  pairBlock12_10 ++
  pairBlock12_11
theorem pairGroup12_0_good : pairBlockGood 12 pairGroup12_0 = true := by
  unfold pairGroup12_0
  simp only [Bool.and_true,pairBlockGood_append,pairBlock12_0_good,pairBlock12_1_good,pairBlock12_2_good,pairBlock12_3_good,pairBlock12_4_good,pairBlock12_5_good,pairBlock12_6_good,pairBlock12_7_good,pairBlock12_8_good,pairBlock12_9_good,pairBlock12_10_good,pairBlock12_11_good]
theorem pairGroup12_0_stats : pairBlockStats 12 pairGroup12_0 = ⟨288,42,true⟩ := by
  unfold pairGroup12_0
  simp only [pairBlockStats_append,pairBlock12_0_stats,pairBlock12_1_stats,pairBlock12_2_stats,pairBlock12_3_stats,pairBlock12_4_stats,pairBlock12_5_stats,pairBlock12_6_stats,pairBlock12_7_stats,pairBlock12_8_stats,pairBlock12_9_stats,pairBlock12_10_stats,pairBlock12_11_stats]
  rfl

#print axioms pairGroup12_0_good
#print axioms pairGroup12_0_stats
end Bgs.FourCutKernel
