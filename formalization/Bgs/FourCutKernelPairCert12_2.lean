import Bgs.FourCutKernelCore

/-! Staged exact kernel certificate, bounded four-cut pair classification. -/
namespace Bgs.FourCutKernel
set_option maxHeartbeats 150000000
set_option maxRecDepth 1000000
private def pairBlock12_24 : List (List Nat) := [[1,2,7,9],[1,2,7,10],[1,2,7,11],[1,2,8,9],[1,2,8,10],[1,2,8,11],[1,2,9,10],[1,2,9,11]]
private theorem pairBlock12_24_good : pairBlockGood 12 pairBlock12_24 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_24_stats : pairBlockStats 12 pairBlock12_24 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_25 : List (List Nat) := [[1,2,10,11],[1,3,4,5],[1,3,4,6],[1,3,4,7],[1,3,4,8],[1,3,4,9],[1,3,4,10],[1,3,4,11]]
private theorem pairBlock12_25_good : pairBlockGood 12 pairBlock12_25 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_25_stats : pairBlockStats 12 pairBlock12_25 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_26 : List (List Nat) := [[1,3,5,6],[1,3,5,7],[1,3,5,8],[1,3,5,9],[1,3,5,10],[1,3,5,11],[1,3,6,7],[1,3,6,8]]
private theorem pairBlock12_26_good : pairBlockGood 12 pairBlock12_26 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_26_stats : pairBlockStats 12 pairBlock12_26 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_27 : List (List Nat) := [[1,3,6,9],[1,3,6,10],[1,3,6,11],[1,3,7,8],[1,3,7,9],[1,3,7,10],[1,3,7,11],[1,3,8,9]]
private theorem pairBlock12_27_good : pairBlockGood 12 pairBlock12_27 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_27_stats : pairBlockStats 12 pairBlock12_27 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_28 : List (List Nat) := [[1,3,8,10],[1,3,8,11],[1,3,9,10],[1,3,9,11],[1,3,10,11],[1,4,5,6],[1,4,5,7],[1,4,5,8]]
private theorem pairBlock12_28_good : pairBlockGood 12 pairBlock12_28 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_28_stats : pairBlockStats 12 pairBlock12_28 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_29 : List (List Nat) := [[1,4,5,9],[1,4,5,10],[1,4,5,11],[1,4,6,7],[1,4,6,8],[1,4,6,9],[1,4,6,10],[1,4,6,11]]
private theorem pairBlock12_29_good : pairBlockGood 12 pairBlock12_29 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_29_stats : pairBlockStats 12 pairBlock12_29 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_30 : List (List Nat) := [[1,4,7,8],[1,4,7,9],[1,4,7,10],[1,4,7,11],[1,4,8,9],[1,4,8,10],[1,4,8,11],[1,4,9,10]]
private theorem pairBlock12_30_good : pairBlockGood 12 pairBlock12_30 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_30_stats : pairBlockStats 12 pairBlock12_30 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_31 : List (List Nat) := [[1,4,9,11],[1,4,10,11],[1,5,6,7],[1,5,6,8],[1,5,6,9],[1,5,6,10],[1,5,6,11],[1,5,7,8]]
private theorem pairBlock12_31_good : pairBlockGood 12 pairBlock12_31 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_31_stats : pairBlockStats 12 pairBlock12_31 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_32 : List (List Nat) := [[1,5,7,9],[1,5,7,10],[1,5,7,11],[1,5,8,9],[1,5,8,10],[1,5,8,11],[1,5,9,10],[1,5,9,11]]
private theorem pairBlock12_32_good : pairBlockGood 12 pairBlock12_32 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_32_stats : pairBlockStats 12 pairBlock12_32 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_33 : List (List Nat) := [[1,5,10,11],[1,6,7,8],[1,6,7,9],[1,6,7,10],[1,6,7,11],[1,6,8,9],[1,6,8,10],[1,6,8,11]]
private theorem pairBlock12_33_good : pairBlockGood 12 pairBlock12_33 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_33_stats : pairBlockStats 12 pairBlock12_33 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_34 : List (List Nat) := [[1,6,9,10],[1,6,9,11],[1,6,10,11],[1,7,8,9],[1,7,8,10],[1,7,8,11],[1,7,9,10],[1,7,9,11]]
private theorem pairBlock12_34_good : pairBlockGood 12 pairBlock12_34 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_34_stats : pairBlockStats 12 pairBlock12_34 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock12_35 : List (List Nat) := [[1,7,10,11],[1,8,9,10],[1,8,9,11],[1,8,10,11],[1,9,10,11],[2,3,4,5],[2,3,4,6],[2,3,4,7]]
private theorem pairBlock12_35_good : pairBlockGood 12 pairBlock12_35 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock12_35_stats : pairBlockStats 12 pairBlock12_35 = ⟨24,14,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
def pairGroup12_2 : List (List Nat) :=
  pairBlock12_24 ++
  pairBlock12_25 ++
  pairBlock12_26 ++
  pairBlock12_27 ++
  pairBlock12_28 ++
  pairBlock12_29 ++
  pairBlock12_30 ++
  pairBlock12_31 ++
  pairBlock12_32 ++
  pairBlock12_33 ++
  pairBlock12_34 ++
  pairBlock12_35
theorem pairGroup12_2_good : pairBlockGood 12 pairGroup12_2 = true := by
  unfold pairGroup12_2
  simp only [Bool.and_true,pairBlockGood_append,pairBlock12_24_good,pairBlock12_25_good,pairBlock12_26_good,pairBlock12_27_good,pairBlock12_28_good,pairBlock12_29_good,pairBlock12_30_good,pairBlock12_31_good,pairBlock12_32_good,pairBlock12_33_good,pairBlock12_34_good,pairBlock12_35_good]
theorem pairGroup12_2_stats : pairBlockStats 12 pairGroup12_2 = ⟨288,14,true⟩ := by
  unfold pairGroup12_2
  simp only [pairBlockStats_append,pairBlock12_24_stats,pairBlock12_25_stats,pairBlock12_26_stats,pairBlock12_27_stats,pairBlock12_28_stats,pairBlock12_29_stats,pairBlock12_30_stats,pairBlock12_31_stats,pairBlock12_32_stats,pairBlock12_33_stats,pairBlock12_34_stats,pairBlock12_35_stats]
  rfl

#print axioms pairGroup12_2_good
#print axioms pairGroup12_2_stats
end Bgs.FourCutKernel
