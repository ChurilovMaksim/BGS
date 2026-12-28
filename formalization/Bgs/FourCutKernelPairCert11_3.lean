import Bgs.FourCutKernelCore

/-! Staged exact kernel certificate, bounded four-cut pair classification. -/
namespace Bgs.FourCutKernel
set_option maxHeartbeats 150000000
set_option maxRecDepth 1000000
private def pairBlock11_36 : List (List Nat) := [[3,6,8,9],[3,6,8,10],[3,6,9,10],[3,7,8,9],[3,7,8,10],[3,7,9,10],[3,8,9,10],[4,5,6,7]]
private theorem pairBlock11_36_good : pairBlockGood 11 pairBlock11_36 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_36_stats : pairBlockStats 11 pairBlock11_36 = ⟨24,12,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_37 : List (List Nat) := [[4,5,6,8],[4,5,6,9],[4,5,6,10],[4,5,7,8],[4,5,7,9],[4,5,7,10],[4,5,8,9],[4,5,8,10]]
private theorem pairBlock11_37_good : pairBlockGood 11 pairBlock11_37 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_37_stats : pairBlockStats 11 pairBlock11_37 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_38 : List (List Nat) := [[4,5,9,10],[4,6,7,8],[4,6,7,9],[4,6,7,10],[4,6,8,9],[4,6,8,10],[4,6,9,10],[4,7,8,9]]
private theorem pairBlock11_38_good : pairBlockGood 11 pairBlock11_38 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_38_stats : pairBlockStats 11 pairBlock11_38 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_39 : List (List Nat) := [[4,7,8,10],[4,7,9,10],[4,8,9,10],[5,6,7,8],[5,6,7,9],[5,6,7,10],[5,6,8,9],[5,6,8,10]]
private theorem pairBlock11_39_good : pairBlockGood 11 pairBlock11_39 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_39_stats : pairBlockStats 11 pairBlock11_39 = ⟨24,12,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_40 : List (List Nat) := [[5,6,9,10],[5,7,8,9],[5,7,8,10],[5,7,9,10],[5,8,9,10],[6,7,8,9],[6,7,8,10],[6,7,9,10]]
private theorem pairBlock11_40_good : pairBlockGood 11 pairBlock11_40 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_40_stats : pairBlockStats 11 pairBlock11_40 = ⟨24,12,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_41 : List (List Nat) := [[6,8,9,10],[7,8,9,10]]
private theorem pairBlock11_41_good : pairBlockGood 11 pairBlock11_41 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_41_stats : pairBlockStats 11 pairBlock11_41 = ⟨6,12,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
def pairGroup11_3 : List (List Nat) :=
  pairBlock11_36 ++
  pairBlock11_37 ++
  pairBlock11_38 ++
  pairBlock11_39 ++
  pairBlock11_40 ++
  pairBlock11_41
theorem pairGroup11_3_good : pairBlockGood 11 pairGroup11_3 = true := by
  unfold pairGroup11_3
  simp only [Bool.and_true,pairBlockGood_append,pairBlock11_36_good,pairBlock11_37_good,pairBlock11_38_good,pairBlock11_39_good,pairBlock11_40_good,pairBlock11_41_good]
theorem pairGroup11_3_stats : pairBlockStats 11 pairGroup11_3 = ⟨126,48,true⟩ := by
  unfold pairGroup11_3
  simp only [pairBlockStats_append,pairBlock11_36_stats,pairBlock11_37_stats,pairBlock11_38_stats,pairBlock11_39_stats,pairBlock11_40_stats,pairBlock11_41_stats]
  rfl

#print axioms pairGroup11_3_good
#print axioms pairGroup11_3_stats
end Bgs.FourCutKernel
