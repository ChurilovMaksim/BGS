import Bgs.FourCutKernelCore

/-! Staged exact kernel certificate, bounded four-cut pair classification. -/
namespace Bgs.FourCutKernel
set_option maxHeartbeats 150000000
set_option maxRecDepth 1000000
private def pairBlock5_0 : List (List Nat) := [[0,1,2,3],[0,1,2,4],[0,1,3,4],[0,2,3,4],[1,2,3,4]]
private theorem pairBlock5_0_good : pairBlockGood 5 pairBlock5_0 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock5_0_stats : pairBlockStats 5 pairBlock5_0 = ⟨15,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
def pairGroup5_0 : List (List Nat) :=
  pairBlock5_0
theorem pairGroup5_0_good : pairBlockGood 5 pairGroup5_0 = true := by
  unfold pairGroup5_0
  simp only [pairBlock5_0_good]
theorem pairGroup5_0_stats : pairBlockStats 5 pairGroup5_0 = ⟨15,0,true⟩ := by
  unfold pairGroup5_0
  simp only [pairBlock5_0_stats]

#print axioms pairGroup5_0_good
#print axioms pairGroup5_0_stats
end Bgs.FourCutKernel
