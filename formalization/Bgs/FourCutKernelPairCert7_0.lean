import Bgs.FourCutKernelCore

/-! Staged exact kernel certificate, bounded four-cut pair classification. -/
namespace Bgs.FourCutKernel
set_option maxHeartbeats 150000000
set_option maxRecDepth 1000000
private def pairBlock7_0 : List (List Nat) := [[0,1,2,3],[0,1,2,4],[0,1,2,5],[0,1,2,6],[0,1,3,4],[0,1,3,5],[0,1,3,6],[0,1,4,5]]
private theorem pairBlock7_0_good : pairBlockGood 7 pairBlock7_0 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock7_0_stats : pairBlockStats 7 pairBlock7_0 = ⟨24,8,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock7_1 : List (List Nat) := [[0,1,4,6],[0,1,5,6],[0,2,3,4],[0,2,3,5],[0,2,3,6],[0,2,4,5],[0,2,4,6],[0,2,5,6]]
private theorem pairBlock7_1_good : pairBlockGood 7 pairBlock7_1 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock7_1_stats : pairBlockStats 7 pairBlock7_1 = ⟨24,4,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock7_2 : List (List Nat) := [[0,3,4,5],[0,3,4,6],[0,3,5,6],[0,4,5,6],[1,2,3,4],[1,2,3,5],[1,2,3,6],[1,2,4,5]]
private theorem pairBlock7_2_good : pairBlockGood 7 pairBlock7_2 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock7_2_stats : pairBlockStats 7 pairBlock7_2 = ⟨24,8,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock7_3 : List (List Nat) := [[1,2,4,6],[1,2,5,6],[1,3,4,5],[1,3,4,6],[1,3,5,6],[1,4,5,6],[2,3,4,5],[2,3,4,6]]
private theorem pairBlock7_3_good : pairBlockGood 7 pairBlock7_3 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock7_3_stats : pairBlockStats 7 pairBlock7_3 = ⟨24,4,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock7_4 : List (List Nat) := [[2,3,5,6],[2,4,5,6],[3,4,5,6]]
private theorem pairBlock7_4_good : pairBlockGood 7 pairBlock7_4 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock7_4_stats : pairBlockStats 7 pairBlock7_4 = ⟨9,4,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
def pairGroup7_0 : List (List Nat) :=
  pairBlock7_0 ++
  pairBlock7_1 ++
  pairBlock7_2 ++
  pairBlock7_3 ++
  pairBlock7_4
theorem pairGroup7_0_good : pairBlockGood 7 pairGroup7_0 = true := by
  unfold pairGroup7_0
  simp only [Bool.and_true,pairBlockGood_append,pairBlock7_0_good,pairBlock7_1_good,pairBlock7_2_good,pairBlock7_3_good,pairBlock7_4_good]
theorem pairGroup7_0_stats : pairBlockStats 7 pairGroup7_0 = ⟨105,28,true⟩ := by
  unfold pairGroup7_0
  simp only [pairBlockStats_append,pairBlock7_0_stats,pairBlock7_1_stats,pairBlock7_2_stats,pairBlock7_3_stats,pairBlock7_4_stats]
  rfl

#print axioms pairGroup7_0_good
#print axioms pairGroup7_0_stats
end Bgs.FourCutKernel
