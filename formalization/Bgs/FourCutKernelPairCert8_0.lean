import Bgs.FourCutKernelCore

/-! Staged exact kernel certificate, bounded four-cut pair classification. -/
namespace Bgs.FourCutKernel
set_option maxHeartbeats 150000000
set_option maxRecDepth 1000000
private def pairBlock8_0 : List (List Nat) := [[0,1,2,3],[0,1,2,4],[0,1,2,5],[0,1,2,6],[0,1,2,7],[0,1,3,4],[0,1,3,5],[0,1,3,6]]
private theorem pairBlock8_0_good : pairBlockGood 8 pairBlock8_0 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock8_0_stats : pairBlockStats 8 pairBlock8_0 = ⟨24,12,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock8_1 : List (List Nat) := [[0,1,3,7],[0,1,4,5],[0,1,4,6],[0,1,4,7],[0,1,5,6],[0,1,5,7],[0,1,6,7],[0,2,3,4]]
private theorem pairBlock8_1_good : pairBlockGood 8 pairBlock8_1 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock8_1_stats : pairBlockStats 8 pairBlock8_1 = ⟨24,6,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock8_2 : List (List Nat) := [[0,2,3,5],[0,2,3,6],[0,2,3,7],[0,2,4,5],[0,2,4,6],[0,2,4,7],[0,2,5,6],[0,2,5,7]]
private theorem pairBlock8_2_good : pairBlockGood 8 pairBlock8_2 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock8_2_stats : pairBlockStats 8 pairBlock8_2 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock8_3 : List (List Nat) := [[0,2,6,7],[0,3,4,5],[0,3,4,6],[0,3,4,7],[0,3,5,6],[0,3,5,7],[0,3,6,7],[0,4,5,6]]
private theorem pairBlock8_3_good : pairBlockGood 8 pairBlock8_3 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock8_3_stats : pairBlockStats 8 pairBlock8_3 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock8_4 : List (List Nat) := [[0,4,5,7],[0,4,6,7],[0,5,6,7],[1,2,3,4],[1,2,3,5],[1,2,3,6],[1,2,3,7],[1,2,4,5]]
private theorem pairBlock8_4_good : pairBlockGood 8 pairBlock8_4 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock8_4_stats : pairBlockStats 8 pairBlock8_4 = ⟨24,12,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock8_5 : List (List Nat) := [[1,2,4,6],[1,2,4,7],[1,2,5,6],[1,2,5,7],[1,2,6,7],[1,3,4,5],[1,3,4,6],[1,3,4,7]]
private theorem pairBlock8_5_good : pairBlockGood 8 pairBlock8_5 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock8_5_stats : pairBlockStats 8 pairBlock8_5 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock8_6 : List (List Nat) := [[1,3,5,6],[1,3,5,7],[1,3,6,7],[1,4,5,6],[1,4,5,7],[1,4,6,7],[1,5,6,7],[2,3,4,5]]
private theorem pairBlock8_6_good : pairBlockGood 8 pairBlock8_6 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock8_6_stats : pairBlockStats 8 pairBlock8_6 = ⟨24,6,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock8_7 : List (List Nat) := [[2,3,4,6],[2,3,4,7],[2,3,5,6],[2,3,5,7],[2,3,6,7],[2,4,5,6],[2,4,5,7],[2,4,6,7]]
private theorem pairBlock8_7_good : pairBlockGood 8 pairBlock8_7 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock8_7_stats : pairBlockStats 8 pairBlock8_7 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock8_8 : List (List Nat) := [[2,5,6,7],[3,4,5,6],[3,4,5,7],[3,4,6,7],[3,5,6,7],[4,5,6,7]]
private theorem pairBlock8_8_good : pairBlockGood 8 pairBlock8_8 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock8_8_stats : pairBlockStats 8 pairBlock8_8 = ⟨18,12,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
def pairGroup8_0 : List (List Nat) :=
  pairBlock8_0 ++
  pairBlock8_1 ++
  pairBlock8_2 ++
  pairBlock8_3 ++
  pairBlock8_4 ++
  pairBlock8_5 ++
  pairBlock8_6 ++
  pairBlock8_7 ++
  pairBlock8_8
theorem pairGroup8_0_good : pairBlockGood 8 pairGroup8_0 = true := by
  unfold pairGroup8_0
  simp only [Bool.and_true,pairBlockGood_append,pairBlock8_0_good,pairBlock8_1_good,pairBlock8_2_good,pairBlock8_3_good,pairBlock8_4_good,pairBlock8_5_good,pairBlock8_6_good,pairBlock8_7_good,pairBlock8_8_good]
theorem pairGroup8_0_stats : pairBlockStats 8 pairGroup8_0 = ⟨210,48,true⟩ := by
  unfold pairGroup8_0
  simp only [pairBlockStats_append,pairBlock8_0_stats,pairBlock8_1_stats,pairBlock8_2_stats,pairBlock8_3_stats,pairBlock8_4_stats,pairBlock8_5_stats,pairBlock8_6_stats,pairBlock8_7_stats,pairBlock8_8_stats]
  rfl

#print axioms pairGroup8_0_good
#print axioms pairGroup8_0_stats
end Bgs.FourCutKernel
