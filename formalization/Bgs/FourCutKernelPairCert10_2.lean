import Bgs.FourCutKernelCore

/-! Staged exact kernel certificate, bounded four-cut pair classification. -/
namespace Bgs.FourCutKernel
set_option maxHeartbeats 150000000
set_option maxRecDepth 1000000
private def pairBlock10_24 : List (List Nat) := [[3,6,7,9],[3,6,8,9],[3,7,8,9],[4,5,6,7],[4,5,6,8],[4,5,6,9],[4,5,7,8],[4,5,7,9]]
private theorem pairBlock10_24_good : pairBlockGood 10 pairBlock10_24 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_24_stats : pairBlockStats 10 pairBlock10_24 = ⟨24,10,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_25 : List (List Nat) := [[4,5,8,9],[4,6,7,8],[4,6,7,9],[4,6,8,9],[4,7,8,9],[5,6,7,8],[5,6,7,9],[5,6,8,9]]
private theorem pairBlock10_25_good : pairBlockGood 10 pairBlock10_25 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_25_stats : pairBlockStats 10 pairBlock10_25 = ⟨24,10,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock10_26 : List (List Nat) := [[5,7,8,9],[6,7,8,9]]
private theorem pairBlock10_26_good : pairBlockGood 10 pairBlock10_26 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock10_26_stats : pairBlockStats 10 pairBlock10_26 = ⟨6,10,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
def pairGroup10_2 : List (List Nat) :=
  pairBlock10_24 ++
  pairBlock10_25 ++
  pairBlock10_26
theorem pairGroup10_2_good : pairBlockGood 10 pairGroup10_2 = true := by
  unfold pairGroup10_2
  simp only [Bool.and_true,pairBlockGood_append,pairBlock10_24_good,pairBlock10_25_good,pairBlock10_26_good]
theorem pairGroup10_2_stats : pairBlockStats 10 pairGroup10_2 = ⟨54,30,true⟩ := by
  unfold pairGroup10_2
  simp only [pairBlockStats_append,pairBlock10_24_stats,pairBlock10_25_stats,pairBlock10_26_stats]
  rfl

#print axioms pairGroup10_2_good
#print axioms pairGroup10_2_stats
end Bgs.FourCutKernel
