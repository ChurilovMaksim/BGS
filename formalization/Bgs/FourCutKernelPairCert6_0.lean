import Bgs.FourCutKernelCore

/-! Staged exact kernel certificate, bounded four-cut pair classification. -/
namespace Bgs.FourCutKernel
set_option maxHeartbeats 150000000
set_option maxRecDepth 1000000
private def pairBlock6_0 : List (List Nat) := [[0,1,2,3],[0,1,2,4],[0,1,2,5],[0,1,3,4],[0,1,3,5],[0,1,4,5],[0,2,3,4],[0,2,3,5]]
private theorem pairBlock6_0_good : pairBlockGood 6 pairBlock6_0 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock6_0_stats : pairBlockStats 6 pairBlock6_0 = ⟨24,6,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock6_1 : List (List Nat) := [[0,2,4,5],[0,3,4,5],[1,2,3,4],[1,2,3,5],[1,2,4,5],[1,3,4,5],[2,3,4,5]]
private theorem pairBlock6_1_good : pairBlockGood 6 pairBlock6_1 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock6_1_stats : pairBlockStats 6 pairBlock6_1 = ⟨21,6,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
def pairGroup6_0 : List (List Nat) :=
  pairBlock6_0 ++
  pairBlock6_1
theorem pairGroup6_0_good : pairBlockGood 6 pairGroup6_0 = true := by
  unfold pairGroup6_0
  simp only [Bool.and_true,pairBlockGood_append,pairBlock6_0_good,pairBlock6_1_good]
theorem pairGroup6_0_stats : pairBlockStats 6 pairGroup6_0 = ⟨45,12,true⟩ := by
  unfold pairGroup6_0
  simp only [pairBlockStats_append,pairBlock6_0_stats,pairBlock6_1_stats]
  rfl

#print axioms pairGroup6_0_good
#print axioms pairGroup6_0_stats
end Bgs.FourCutKernel
