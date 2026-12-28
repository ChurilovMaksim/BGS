import Bgs.FourCutKernelCore

/-! Staged exact kernel certificate, bounded four-cut pair classification. -/
namespace Bgs.FourCutKernel
set_option maxHeartbeats 150000000
set_option maxRecDepth 1000000
private def pairBlock11_0 : List (List Nat) := [[0,1,2,3],[0,1,2,4],[0,1,2,5],[0,1,2,6],[0,1,2,7],[0,1,2,8],[0,1,2,9],[0,1,2,10]]
private theorem pairBlock11_0_good : pairBlockGood 11 pairBlock11_0 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_0_stats : pairBlockStats 11 pairBlock11_0 = ⟨24,24,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_1 : List (List Nat) := [[0,1,3,4],[0,1,3,5],[0,1,3,6],[0,1,3,7],[0,1,3,8],[0,1,3,9],[0,1,3,10],[0,1,4,5]]
private theorem pairBlock11_1_good : pairBlockGood 11 pairBlock11_1 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_1_stats : pairBlockStats 11 pairBlock11_1 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_2 : List (List Nat) := [[0,1,4,6],[0,1,4,7],[0,1,4,8],[0,1,4,9],[0,1,4,10],[0,1,5,6],[0,1,5,7],[0,1,5,8]]
private theorem pairBlock11_2_good : pairBlockGood 11 pairBlock11_2 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_2_stats : pairBlockStats 11 pairBlock11_2 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_3 : List (List Nat) := [[0,1,5,9],[0,1,5,10],[0,1,6,7],[0,1,6,8],[0,1,6,9],[0,1,6,10],[0,1,7,8],[0,1,7,9]]
private theorem pairBlock11_3_good : pairBlockGood 11 pairBlock11_3 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_3_stats : pairBlockStats 11 pairBlock11_3 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_4 : List (List Nat) := [[0,1,7,10],[0,1,8,9],[0,1,8,10],[0,1,9,10],[0,2,3,4],[0,2,3,5],[0,2,3,6],[0,2,3,7]]
private theorem pairBlock11_4_good : pairBlockGood 11 pairBlock11_4 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_4_stats : pairBlockStats 11 pairBlock11_4 = ⟨24,12,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_5 : List (List Nat) := [[0,2,3,8],[0,2,3,9],[0,2,3,10],[0,2,4,5],[0,2,4,6],[0,2,4,7],[0,2,4,8],[0,2,4,9]]
private theorem pairBlock11_5_good : pairBlockGood 11 pairBlock11_5 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_5_stats : pairBlockStats 11 pairBlock11_5 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_6 : List (List Nat) := [[0,2,4,10],[0,2,5,6],[0,2,5,7],[0,2,5,8],[0,2,5,9],[0,2,5,10],[0,2,6,7],[0,2,6,8]]
private theorem pairBlock11_6_good : pairBlockGood 11 pairBlock11_6 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_6_stats : pairBlockStats 11 pairBlock11_6 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_7 : List (List Nat) := [[0,2,6,9],[0,2,6,10],[0,2,7,8],[0,2,7,9],[0,2,7,10],[0,2,8,9],[0,2,8,10],[0,2,9,10]]
private theorem pairBlock11_7_good : pairBlockGood 11 pairBlock11_7 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_7_stats : pairBlockStats 11 pairBlock11_7 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_8 : List (List Nat) := [[0,3,4,5],[0,3,4,6],[0,3,4,7],[0,3,4,8],[0,3,4,9],[0,3,4,10],[0,3,5,6],[0,3,5,7]]
private theorem pairBlock11_8_good : pairBlockGood 11 pairBlock11_8 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_8_stats : pairBlockStats 11 pairBlock11_8 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_9 : List (List Nat) := [[0,3,5,8],[0,3,5,9],[0,3,5,10],[0,3,6,7],[0,3,6,8],[0,3,6,9],[0,3,6,10],[0,3,7,8]]
private theorem pairBlock11_9_good : pairBlockGood 11 pairBlock11_9 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_9_stats : pairBlockStats 11 pairBlock11_9 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_10 : List (List Nat) := [[0,3,7,9],[0,3,7,10],[0,3,8,9],[0,3,8,10],[0,3,9,10],[0,4,5,6],[0,4,5,7],[0,4,5,8]]
private theorem pairBlock11_10_good : pairBlockGood 11 pairBlock11_10 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_10_stats : pairBlockStats 11 pairBlock11_10 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_11 : List (List Nat) := [[0,4,5,9],[0,4,5,10],[0,4,6,7],[0,4,6,8],[0,4,6,9],[0,4,6,10],[0,4,7,8],[0,4,7,9]]
private theorem pairBlock11_11_good : pairBlockGood 11 pairBlock11_11 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_11_stats : pairBlockStats 11 pairBlock11_11 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
def pairGroup11_0 : List (List Nat) :=
  pairBlock11_0 ++
  pairBlock11_1 ++
  pairBlock11_2 ++
  pairBlock11_3 ++
  pairBlock11_4 ++
  pairBlock11_5 ++
  pairBlock11_6 ++
  pairBlock11_7 ++
  pairBlock11_8 ++
  pairBlock11_9 ++
  pairBlock11_10 ++
  pairBlock11_11
theorem pairGroup11_0_good : pairBlockGood 11 pairGroup11_0 = true := by
  unfold pairGroup11_0
  simp only [Bool.and_true,pairBlockGood_append,pairBlock11_0_good,pairBlock11_1_good,pairBlock11_2_good,pairBlock11_3_good,pairBlock11_4_good,pairBlock11_5_good,pairBlock11_6_good,pairBlock11_7_good,pairBlock11_8_good,pairBlock11_9_good,pairBlock11_10_good,pairBlock11_11_good]
theorem pairGroup11_0_stats : pairBlockStats 11 pairGroup11_0 = ⟨288,36,true⟩ := by
  unfold pairGroup11_0
  simp only [pairBlockStats_append,pairBlock11_0_stats,pairBlock11_1_stats,pairBlock11_2_stats,pairBlock11_3_stats,pairBlock11_4_stats,pairBlock11_5_stats,pairBlock11_6_stats,pairBlock11_7_stats,pairBlock11_8_stats,pairBlock11_9_stats,pairBlock11_10_stats,pairBlock11_11_stats]
  rfl

#print axioms pairGroup11_0_good
#print axioms pairGroup11_0_stats
end Bgs.FourCutKernel
