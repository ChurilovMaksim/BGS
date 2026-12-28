import Bgs.FourCutKernelCore

/-! Staged exact kernel certificate, bounded four-cut pair classification. -/
namespace Bgs.FourCutKernel
set_option maxHeartbeats 150000000
set_option maxRecDepth 1000000
private def pairBlock9_0 : List (List Nat) := [[0,1,2,3],[0,1,2,4],[0,1,2,5],[0,1,2,6],[0,1,2,7],[0,1,2,8],[0,1,3,4],[0,1,3,5]]
private theorem pairBlock9_0_good : pairBlockGood 9 pairBlock9_0 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock9_0_stats : pairBlockStats 9 pairBlock9_0 = ⟨24,16,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock9_1 : List (List Nat) := [[0,1,3,6],[0,1,3,7],[0,1,3,8],[0,1,4,5],[0,1,4,6],[0,1,4,7],[0,1,4,8],[0,1,5,6]]
private theorem pairBlock9_1_good : pairBlockGood 9 pairBlock9_1 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock9_1_stats : pairBlockStats 9 pairBlock9_1 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock9_2 : List (List Nat) := [[0,1,5,7],[0,1,5,8],[0,1,6,7],[0,1,6,8],[0,1,7,8],[0,2,3,4],[0,2,3,5],[0,2,3,6]]
private theorem pairBlock9_2_good : pairBlockGood 9 pairBlock9_2 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock9_2_stats : pairBlockStats 9 pairBlock9_2 = ⟨24,8,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock9_3 : List (List Nat) := [[0,2,3,7],[0,2,3,8],[0,2,4,5],[0,2,4,6],[0,2,4,7],[0,2,4,8],[0,2,5,6],[0,2,5,7]]
private theorem pairBlock9_3_good : pairBlockGood 9 pairBlock9_3 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock9_3_stats : pairBlockStats 9 pairBlock9_3 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock9_4 : List (List Nat) := [[0,2,5,8],[0,2,6,7],[0,2,6,8],[0,2,7,8],[0,3,4,5],[0,3,4,6],[0,3,4,7],[0,3,4,8]]
private theorem pairBlock9_4_good : pairBlockGood 9 pairBlock9_4 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock9_4_stats : pairBlockStats 9 pairBlock9_4 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock9_5 : List (List Nat) := [[0,3,5,6],[0,3,5,7],[0,3,5,8],[0,3,6,7],[0,3,6,8],[0,3,7,8],[0,4,5,6],[0,4,5,7]]
private theorem pairBlock9_5_good : pairBlockGood 9 pairBlock9_5 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock9_5_stats : pairBlockStats 9 pairBlock9_5 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock9_6 : List (List Nat) := [[0,4,5,8],[0,4,6,7],[0,4,6,8],[0,4,7,8],[0,5,6,7],[0,5,6,8],[0,5,7,8],[0,6,7,8]]
private theorem pairBlock9_6_good : pairBlockGood 9 pairBlock9_6 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock9_6_stats : pairBlockStats 9 pairBlock9_6 = ⟨24,8,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock9_7 : List (List Nat) := [[1,2,3,4],[1,2,3,5],[1,2,3,6],[1,2,3,7],[1,2,3,8],[1,2,4,5],[1,2,4,6],[1,2,4,7]]
private theorem pairBlock9_7_good : pairBlockGood 9 pairBlock9_7 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock9_7_stats : pairBlockStats 9 pairBlock9_7 = ⟨24,8,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock9_8 : List (List Nat) := [[1,2,4,8],[1,2,5,6],[1,2,5,7],[1,2,5,8],[1,2,6,7],[1,2,6,8],[1,2,7,8],[1,3,4,5]]
private theorem pairBlock9_8_good : pairBlockGood 9 pairBlock9_8 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock9_8_stats : pairBlockStats 9 pairBlock9_8 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock9_9 : List (List Nat) := [[1,3,4,6],[1,3,4,7],[1,3,4,8],[1,3,5,6],[1,3,5,7],[1,3,5,8],[1,3,6,7],[1,3,6,8]]
private theorem pairBlock9_9_good : pairBlockGood 9 pairBlock9_9 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock9_9_stats : pairBlockStats 9 pairBlock9_9 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock9_10 : List (List Nat) := [[1,3,7,8],[1,4,5,6],[1,4,5,7],[1,4,5,8],[1,4,6,7],[1,4,6,8],[1,4,7,8],[1,5,6,7]]
private theorem pairBlock9_10_good : pairBlockGood 9 pairBlock9_10 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock9_10_stats : pairBlockStats 9 pairBlock9_10 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock9_11 : List (List Nat) := [[1,5,6,8],[1,5,7,8],[1,6,7,8],[2,3,4,5],[2,3,4,6],[2,3,4,7],[2,3,4,8],[2,3,5,6]]
private theorem pairBlock9_11_good : pairBlockGood 9 pairBlock9_11 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock9_11_stats : pairBlockStats 9 pairBlock9_11 = ⟨24,8,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
def pairGroup9_0 : List (List Nat) :=
  pairBlock9_0 ++
  pairBlock9_1 ++
  pairBlock9_2 ++
  pairBlock9_3 ++
  pairBlock9_4 ++
  pairBlock9_5 ++
  pairBlock9_6 ++
  pairBlock9_7 ++
  pairBlock9_8 ++
  pairBlock9_9 ++
  pairBlock9_10 ++
  pairBlock9_11
theorem pairGroup9_0_good : pairBlockGood 9 pairGroup9_0 = true := by
  unfold pairGroup9_0
  simp only [Bool.and_true,pairBlockGood_append,pairBlock9_0_good,pairBlock9_1_good,pairBlock9_2_good,pairBlock9_3_good,pairBlock9_4_good,pairBlock9_5_good,pairBlock9_6_good,pairBlock9_7_good,pairBlock9_8_good,pairBlock9_9_good,pairBlock9_10_good,pairBlock9_11_good]
theorem pairGroup9_0_stats : pairBlockStats 9 pairGroup9_0 = ⟨288,48,true⟩ := by
  unfold pairGroup9_0
  simp only [pairBlockStats_append,pairBlock9_0_stats,pairBlock9_1_stats,pairBlock9_2_stats,pairBlock9_3_stats,pairBlock9_4_stats,pairBlock9_5_stats,pairBlock9_6_stats,pairBlock9_7_stats,pairBlock9_8_stats,pairBlock9_9_stats,pairBlock9_10_stats,pairBlock9_11_stats]
  rfl

#print axioms pairGroup9_0_good
#print axioms pairGroup9_0_stats
end Bgs.FourCutKernel
