import Bgs.FourCutKernelCore

/-! Staged exact kernel certificate, bounded four-cut pair classification. -/
namespace Bgs.FourCutKernel
set_option maxHeartbeats 150000000
set_option maxRecDepth 1000000
private def pairBlock12_36 : List (List Nat) := [[2,3,4,8],[2,3,4,9],[2,3,4,10],[2,3,4,11],[2,3,5,6],[2,3,5,7],[2,3,5,8],[2,3,5,9]]
private theorem pairBlock12_36_good : pairBlockGood 12 pairBlock12_36 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_36_stats : pairBlockStats 12 pairBlock12_36 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_37 : List (List Nat) := [[2,3,5,10],[2,3,5,11],[2,3,6,7],[2,3,6,8],[2,3,6,9],[2,3,6,10],[2,3,6,11],[2,3,7,8]]
private theorem pairBlock12_37_good : pairBlockGood 12 pairBlock12_37 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_37_stats : pairBlockStats 12 pairBlock12_37 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_38 : List (List Nat) := [[2,3,7,9],[2,3,7,10],[2,3,7,11],[2,3,8,9],[2,3,8,10],[2,3,8,11],[2,3,9,10],[2,3,9,11]]
private theorem pairBlock12_38_good : pairBlockGood 12 pairBlock12_38 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_38_stats : pairBlockStats 12 pairBlock12_38 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_39 : List (List Nat) := [[2,3,10,11],[2,4,5,6],[2,4,5,7],[2,4,5,8],[2,4,5,9],[2,4,5,10],[2,4,5,11],[2,4,6,7]]
private theorem pairBlock12_39_good : pairBlockGood 12 pairBlock12_39 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_39_stats : pairBlockStats 12 pairBlock12_39 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_40 : List (List Nat) := [[2,4,6,8],[2,4,6,9],[2,4,6,10],[2,4,6,11],[2,4,7,8],[2,4,7,9],[2,4,7,10],[2,4,7,11]]
private theorem pairBlock12_40_good : pairBlockGood 12 pairBlock12_40 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_40_stats : pairBlockStats 12 pairBlock12_40 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_41 : List (List Nat) := [[2,4,8,9],[2,4,8,10],[2,4,8,11],[2,4,9,10],[2,4,9,11],[2,4,10,11],[2,5,6,7],[2,5,6,8]]
private theorem pairBlock12_41_good : pairBlockGood 12 pairBlock12_41 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_41_stats : pairBlockStats 12 pairBlock12_41 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_42 : List (List Nat) := [[2,5,6,9],[2,5,6,10],[2,5,6,11],[2,5,7,8],[2,5,7,9],[2,5,7,10],[2,5,7,11],[2,5,8,9]]
private theorem pairBlock12_42_good : pairBlockGood 12 pairBlock12_42 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_42_stats : pairBlockStats 12 pairBlock12_42 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_43 : List (List Nat) := [[2,5,8,10],[2,5,8,11],[2,5,9,10],[2,5,9,11],[2,5,10,11],[2,6,7,8],[2,6,7,9],[2,6,7,10]]
private theorem pairBlock12_43_good : pairBlockGood 12 pairBlock12_43 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_43_stats : pairBlockStats 12 pairBlock12_43 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_44 : List (List Nat) := [[2,6,7,11],[2,6,8,9],[2,6,8,10],[2,6,8,11],[2,6,9,10],[2,6,9,11],[2,6,10,11],[2,7,8,9]]
private theorem pairBlock12_44_good : pairBlockGood 12 pairBlock12_44 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_44_stats : pairBlockStats 12 pairBlock12_44 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_45 : List (List Nat) := [[2,7,8,10],[2,7,8,11],[2,7,9,10],[2,7,9,11],[2,7,10,11],[2,8,9,10],[2,8,9,11],[2,8,10,11]]
private theorem pairBlock12_45_good : pairBlockGood 12 pairBlock12_45 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_45_stats : pairBlockStats 12 pairBlock12_45 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_46 : List (List Nat) := [[2,9,10,11],[3,4,5,6],[3,4,5,7],[3,4,5,8],[3,4,5,9],[3,4,5,10],[3,4,5,11],[3,4,6,7]]
private theorem pairBlock12_46_good : pairBlockGood 12 pairBlock12_46 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_46_stats : pairBlockStats 12 pairBlock12_46 = ⟨24,14,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_47 : List (List Nat) := [[3,4,6,8],[3,4,6,9],[3,4,6,10],[3,4,6,11],[3,4,7,8],[3,4,7,9],[3,4,7,10],[3,4,7,11]]
private theorem pairBlock12_47_good : pairBlockGood 12 pairBlock12_47 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_47_stats : pairBlockStats 12 pairBlock12_47 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
def pairGroup12_3 : List (List Nat) :=
  pairBlock12_36 ++
  pairBlock12_37 ++
  pairBlock12_38 ++
  pairBlock12_39 ++
  pairBlock12_40 ++
  pairBlock12_41 ++
  pairBlock12_42 ++
  pairBlock12_43 ++
  pairBlock12_44 ++
  pairBlock12_45 ++
  pairBlock12_46 ++
  pairBlock12_47
theorem pairGroup12_3_good : pairBlockGood 12 pairGroup12_3 = true := by
  unfold pairGroup12_3
  simp only [Bool.and_true,pairBlockGood_append,pairBlock12_36_good,pairBlock12_37_good,pairBlock12_38_good,pairBlock12_39_good,pairBlock12_40_good,pairBlock12_41_good,pairBlock12_42_good,pairBlock12_43_good,pairBlock12_44_good,pairBlock12_45_good,pairBlock12_46_good,pairBlock12_47_good]
theorem pairGroup12_3_stats : pairBlockStats 12 pairGroup12_3 = ⟨288,14,true⟩ := by
  unfold pairGroup12_3
  simp only [pairBlockStats_append,pairBlock12_36_stats,pairBlock12_37_stats,pairBlock12_38_stats,pairBlock12_39_stats,pairBlock12_40_stats,pairBlock12_41_stats,pairBlock12_42_stats,pairBlock12_43_stats,pairBlock12_44_stats,pairBlock12_45_stats,pairBlock12_46_stats,pairBlock12_47_stats]
  rfl

#print axioms pairGroup12_3_good
#print axioms pairGroup12_3_stats
end Bgs.FourCutKernel
