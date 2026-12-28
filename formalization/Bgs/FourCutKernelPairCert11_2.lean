import Bgs.FourCutKernelCore

/-! Staged exact kernel certificate, bounded four-cut pair classification. -/
namespace Bgs.FourCutKernel
set_option maxHeartbeats 150000000
set_option maxRecDepth 1000000
private def pairBlock11_24 : List (List Nat) := [[1,5,8,10],[1,5,9,10],[1,6,7,8],[1,6,7,9],[1,6,7,10],[1,6,8,9],[1,6,8,10],[1,6,9,10]]
private theorem pairBlock11_24_good : pairBlockGood 11 pairBlock11_24 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_24_stats : pairBlockStats 11 pairBlock11_24 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_25 : List (List Nat) := [[1,7,8,9],[1,7,8,10],[1,7,9,10],[1,8,9,10],[2,3,4,5],[2,3,4,6],[2,3,4,7],[2,3,4,8]]
private theorem pairBlock11_25_good : pairBlockGood 11 pairBlock11_25 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_25_stats : pairBlockStats 11 pairBlock11_25 = ⟨24,12,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_26 : List (List Nat) := [[2,3,4,9],[2,3,4,10],[2,3,5,6],[2,3,5,7],[2,3,5,8],[2,3,5,9],[2,3,5,10],[2,3,6,7]]
private theorem pairBlock11_26_good : pairBlockGood 11 pairBlock11_26 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_26_stats : pairBlockStats 11 pairBlock11_26 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_27 : List (List Nat) := [[2,3,6,8],[2,3,6,9],[2,3,6,10],[2,3,7,8],[2,3,7,9],[2,3,7,10],[2,3,8,9],[2,3,8,10]]
private theorem pairBlock11_27_good : pairBlockGood 11 pairBlock11_27 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_27_stats : pairBlockStats 11 pairBlock11_27 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_28 : List (List Nat) := [[2,3,9,10],[2,4,5,6],[2,4,5,7],[2,4,5,8],[2,4,5,9],[2,4,5,10],[2,4,6,7],[2,4,6,8]]
private theorem pairBlock11_28_good : pairBlockGood 11 pairBlock11_28 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_28_stats : pairBlockStats 11 pairBlock11_28 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_29 : List (List Nat) := [[2,4,6,9],[2,4,6,10],[2,4,7,8],[2,4,7,9],[2,4,7,10],[2,4,8,9],[2,4,8,10],[2,4,9,10]]
private theorem pairBlock11_29_good : pairBlockGood 11 pairBlock11_29 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_29_stats : pairBlockStats 11 pairBlock11_29 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_30 : List (List Nat) := [[2,5,6,7],[2,5,6,8],[2,5,6,9],[2,5,6,10],[2,5,7,8],[2,5,7,9],[2,5,7,10],[2,5,8,9]]
private theorem pairBlock11_30_good : pairBlockGood 11 pairBlock11_30 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_30_stats : pairBlockStats 11 pairBlock11_30 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_31 : List (List Nat) := [[2,5,8,10],[2,5,9,10],[2,6,7,8],[2,6,7,9],[2,6,7,10],[2,6,8,9],[2,6,8,10],[2,6,9,10]]
private theorem pairBlock11_31_good : pairBlockGood 11 pairBlock11_31 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_31_stats : pairBlockStats 11 pairBlock11_31 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_32 : List (List Nat) := [[2,7,8,9],[2,7,8,10],[2,7,9,10],[2,8,9,10],[3,4,5,6],[3,4,5,7],[3,4,5,8],[3,4,5,9]]
private theorem pairBlock11_32_good : pairBlockGood 11 pairBlock11_32 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_32_stats : pairBlockStats 11 pairBlock11_32 = ⟨24,12,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_33 : List (List Nat) := [[3,4,5,10],[3,4,6,7],[3,4,6,8],[3,4,6,9],[3,4,6,10],[3,4,7,8],[3,4,7,9],[3,4,7,10]]
private theorem pairBlock11_33_good : pairBlockGood 11 pairBlock11_33 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_33_stats : pairBlockStats 11 pairBlock11_33 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_34 : List (List Nat) := [[3,4,8,9],[3,4,8,10],[3,4,9,10],[3,5,6,7],[3,5,6,8],[3,5,6,9],[3,5,6,10],[3,5,7,8]]
private theorem pairBlock11_34_good : pairBlockGood 11 pairBlock11_34 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_34_stats : pairBlockStats 11 pairBlock11_34 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
private def pairBlock11_35 : List (List Nat) := [[3,5,7,9],[3,5,7,10],[3,5,8,9],[3,5,8,10],[3,5,9,10],[3,6,7,8],[3,6,7,9],[3,6,7,10]]
private theorem pairBlock11_35_good : pairBlockGood 11 pairBlock11_35 = true := by
  rw [pairBlockGood_compact]
  decide +kernel
private theorem pairBlock11_35_stats : pairBlockStats 11 pairBlock11_35 = ⟨24,0,true⟩ := by
  rw [pairBlockStats_compact]
  decide +kernel
def pairGroup11_2 : List (List Nat) :=
  pairBlock11_24 ++
  pairBlock11_25 ++
  pairBlock11_26 ++
  pairBlock11_27 ++
  pairBlock11_28 ++
  pairBlock11_29 ++
  pairBlock11_30 ++
  pairBlock11_31 ++
  pairBlock11_32 ++
  pairBlock11_33 ++
  pairBlock11_34 ++
  pairBlock11_35
theorem pairGroup11_2_good : pairBlockGood 11 pairGroup11_2 = true := by
  unfold pairGroup11_2
  simp only [Bool.and_true,pairBlockGood_append,pairBlock11_24_good,pairBlock11_25_good,pairBlock11_26_good,pairBlock11_27_good,pairBlock11_28_good,pairBlock11_29_good,pairBlock11_30_good,pairBlock11_31_good,pairBlock11_32_good,pairBlock11_33_good,pairBlock11_34_good,pairBlock11_35_good]
theorem pairGroup11_2_stats : pairBlockStats 11 pairGroup11_2 = ⟨288,24,true⟩ := by
  unfold pairGroup11_2
  simp only [pairBlockStats_append,pairBlock11_24_stats,pairBlock11_25_stats,pairBlock11_26_stats,pairBlock11_27_stats,pairBlock11_28_stats,pairBlock11_29_stats,pairBlock11_30_stats,pairBlock11_31_stats,pairBlock11_32_stats,pairBlock11_33_stats,pairBlock11_34_stats,pairBlock11_35_stats]
  rfl

#print axioms pairGroup11_2_good
#print axioms pairGroup11_2_stats
end Bgs.FourCutKernel
