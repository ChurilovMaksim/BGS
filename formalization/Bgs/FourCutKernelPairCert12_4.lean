import Bgs.FourCutKernelCore

/-! Staged exact kernel certificate, bounded four-cut pair classification. -/
namespace Bgs.FourCutKernel
set_option maxHeartbeats 150000000
set_option maxRecDepth 1000000
private def pairBlock12_48 : List (List Nat) := [[3,4,8,9],[3,4,8,10],[3,4,8,11],[3,4,9,10],[3,4,9,11],[3,4,10,11],[3,5,6,7],[3,5,6,8]]
private theorem pairBlock12_48_good : pairBlockGood 12 pairBlock12_48 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_48_stats : pairBlockStats 12 pairBlock12_48 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_49 : List (List Nat) := [[3,5,6,9],[3,5,6,10],[3,5,6,11],[3,5,7,8],[3,5,7,9],[3,5,7,10],[3,5,7,11],[3,5,8,9]]
private theorem pairBlock12_49_good : pairBlockGood 12 pairBlock12_49 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_49_stats : pairBlockStats 12 pairBlock12_49 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_50 : List (List Nat) := [[3,5,8,10],[3,5,8,11],[3,5,9,10],[3,5,9,11],[3,5,10,11],[3,6,7,8],[3,6,7,9],[3,6,7,10]]
private theorem pairBlock12_50_good : pairBlockGood 12 pairBlock12_50 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_50_stats : pairBlockStats 12 pairBlock12_50 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_51 : List (List Nat) := [[3,6,7,11],[3,6,8,9],[3,6,8,10],[3,6,8,11],[3,6,9,10],[3,6,9,11],[3,6,10,11],[3,7,8,9]]
private theorem pairBlock12_51_good : pairBlockGood 12 pairBlock12_51 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_51_stats : pairBlockStats 12 pairBlock12_51 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_52 : List (List Nat) := [[3,7,8,10],[3,7,8,11],[3,7,9,10],[3,7,9,11],[3,7,10,11],[3,8,9,10],[3,8,9,11],[3,8,10,11]]
private theorem pairBlock12_52_good : pairBlockGood 12 pairBlock12_52 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_52_stats : pairBlockStats 12 pairBlock12_52 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_53 : List (List Nat) := [[3,9,10,11],[4,5,6,7],[4,5,6,8],[4,5,6,9],[4,5,6,10],[4,5,6,11],[4,5,7,8],[4,5,7,9]]
private theorem pairBlock12_53_good : pairBlockGood 12 pairBlock12_53 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_53_stats : pairBlockStats 12 pairBlock12_53 = ⟨24,14,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_54 : List (List Nat) := [[4,5,7,10],[4,5,7,11],[4,5,8,9],[4,5,8,10],[4,5,8,11],[4,5,9,10],[4,5,9,11],[4,5,10,11]]
private theorem pairBlock12_54_good : pairBlockGood 12 pairBlock12_54 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_54_stats : pairBlockStats 12 pairBlock12_54 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_55 : List (List Nat) := [[4,6,7,8],[4,6,7,9],[4,6,7,10],[4,6,7,11],[4,6,8,9],[4,6,8,10],[4,6,8,11],[4,6,9,10]]
private theorem pairBlock12_55_good : pairBlockGood 12 pairBlock12_55 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_55_stats : pairBlockStats 12 pairBlock12_55 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_56 : List (List Nat) := [[4,6,9,11],[4,6,10,11],[4,7,8,9],[4,7,8,10],[4,7,8,11],[4,7,9,10],[4,7,9,11],[4,7,10,11]]
private theorem pairBlock12_56_good : pairBlockGood 12 pairBlock12_56 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_56_stats : pairBlockStats 12 pairBlock12_56 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_57 : List (List Nat) := [[4,8,9,10],[4,8,9,11],[4,8,10,11],[4,9,10,11],[5,6,7,8],[5,6,7,9],[5,6,7,10],[5,6,7,11]]
private theorem pairBlock12_57_good : pairBlockGood 12 pairBlock12_57 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_57_stats : pairBlockStats 12 pairBlock12_57 = ⟨24,14,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_58 : List (List Nat) := [[5,6,8,9],[5,6,8,10],[5,6,8,11],[5,6,9,10],[5,6,9,11],[5,6,10,11],[5,7,8,9],[5,7,8,10]]
private theorem pairBlock12_58_good : pairBlockGood 12 pairBlock12_58 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_58_stats : pairBlockStats 12 pairBlock12_58 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_59 : List (List Nat) := [[5,7,8,11],[5,7,9,10],[5,7,9,11],[5,7,10,11],[5,8,9,10],[5,8,9,11],[5,8,10,11],[5,9,10,11]]
private theorem pairBlock12_59_good : pairBlockGood 12 pairBlock12_59 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_59_stats : pairBlockStats 12 pairBlock12_59 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
def pairGroup12_4 : List (List Nat) :=
  pairBlock12_48 ++
  pairBlock12_49 ++
  pairBlock12_50 ++
  pairBlock12_51 ++
  pairBlock12_52 ++
  pairBlock12_53 ++
  pairBlock12_54 ++
  pairBlock12_55 ++
  pairBlock12_56 ++
  pairBlock12_57 ++
  pairBlock12_58 ++
  pairBlock12_59
theorem pairGroup12_4_good : pairBlockGood 12 pairGroup12_4 = true := by
  unfold pairGroup12_4
  simp only [Bool.and_true,pairBlockGood_append,pairBlock12_48_good,pairBlock12_49_good,pairBlock12_50_good,pairBlock12_51_good,pairBlock12_52_good,pairBlock12_53_good,pairBlock12_54_good,pairBlock12_55_good,pairBlock12_56_good,pairBlock12_57_good,pairBlock12_58_good,pairBlock12_59_good]
theorem pairGroup12_4_stats : pairBlockStats 12 pairGroup12_4 = ⟨288,28,true⟩ := by
  unfold pairGroup12_4
  simp only [pairBlockStats_append,pairBlock12_48_stats,pairBlock12_49_stats,pairBlock12_50_stats,pairBlock12_51_stats,pairBlock12_52_stats,pairBlock12_53_stats,pairBlock12_54_stats,pairBlock12_55_stats,pairBlock12_56_stats,pairBlock12_57_stats,pairBlock12_58_stats,pairBlock12_59_stats]
  rfl

#print axioms pairGroup12_4_good
#print axioms pairGroup12_4_stats
end Bgs.FourCutKernel
