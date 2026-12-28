import Bgs.FourCutKernelPairCert5_0
import Bgs.FourCutKernelPairCert6_0
import Bgs.FourCutKernelPairCert7_0
import Bgs.FourCutKernelPairCert8_0
import Bgs.FourCutKernelPairCert9_0
import Bgs.FourCutKernelPairCert9_1
import Bgs.FourCutKernelPairCert10_0
import Bgs.FourCutKernelPairCert10_1
import Bgs.FourCutKernelPairCert10_2
import Bgs.FourCutKernelPairCert11_0
import Bgs.FourCutKernelPairCert11_1
import Bgs.FourCutKernelPairCert11_2
import Bgs.FourCutKernelPairCert11_3
import Bgs.FourCutKernelPairCert12_0
import Bgs.FourCutKernelPairCert12_1
import Bgs.FourCutKernelPairCert12_2
import Bgs.FourCutKernelPairCert12_3
import Bgs.FourCutKernelPairCert12_4
import Bgs.FourCutKernelPairCert12_5

/-! Complete bounded four-cut classification. The exact original predicates and
structural proofs live in FourCutKernelCore; small independently built
certificate modules verify the exhaustive pair range. -/
namespace Bgs.FourCutKernel
set_option maxHeartbeats 150000000
set_option maxRecDepth 1000000
private theorem choose5_pair_split : choose 4 (List.range 5) =
  pairGroup5_0 := by decide +kernel
private theorem allPairGood5_cert : pairBlockGood 5 (choose 4 (List.range 5)) = true := by
  rw [choose5_pair_split]
  simp only [pairGroup5_0_good]
private theorem atSize5_pair : atSize 5 false = ⟨15,0,true⟩ := by
  rw [pairAtSize_from_block 5 allPairGood5_cert,choose5_pair_split]
  simp only [pairGroup5_0_stats]
private theorem choose6_pair_split : choose 4 (List.range 6) =
  pairGroup6_0 := by decide +kernel
private theorem allPairGood6_cert : pairBlockGood 6 (choose 4 (List.range 6)) = true := by
  rw [choose6_pair_split]
  simp only [pairGroup6_0_good]
private theorem atSize6_pair : atSize 6 false = ⟨45,12,true⟩ := by
  rw [pairAtSize_from_block 6 allPairGood6_cert,choose6_pair_split]
  simp only [pairGroup6_0_stats]
private theorem choose7_pair_split : choose 4 (List.range 7) =
  pairGroup7_0 := by decide +kernel
private theorem allPairGood7_cert : pairBlockGood 7 (choose 4 (List.range 7)) = true := by
  rw [choose7_pair_split]
  simp only [pairGroup7_0_good]
private theorem atSize7_pair : atSize 7 false = ⟨105,28,true⟩ := by
  rw [pairAtSize_from_block 7 allPairGood7_cert,choose7_pair_split]
  simp only [pairGroup7_0_stats]
private theorem choose8_pair_split : choose 4 (List.range 8) =
  pairGroup8_0 := by decide +kernel
private theorem allPairGood8_cert : pairBlockGood 8 (choose 4 (List.range 8)) = true := by
  rw [choose8_pair_split]
  simp only [pairGroup8_0_good]
private theorem atSize8_pair : atSize 8 false = ⟨210,48,true⟩ := by
  rw [pairAtSize_from_block 8 allPairGood8_cert,choose8_pair_split]
  simp only [pairGroup8_0_stats]
private theorem choose9_pair_split : choose 4 (List.range 9) =
  pairGroup9_0 ++
  pairGroup9_1 := by decide +kernel
private theorem allPairGood9_cert : pairBlockGood 9 (choose 4 (List.range 9)) = true := by
  rw [choose9_pair_split]
  simp only [Bool.and_true,pairBlockGood_append,pairGroup9_0_good,pairGroup9_1_good]
private theorem atSize9_pair : atSize 9 false = ⟨378,72,true⟩ := by
  rw [pairAtSize_from_block 9 allPairGood9_cert,choose9_pair_split]
  simp only [pairBlockStats_append,pairGroup9_0_stats,pairGroup9_1_stats]
  rfl
private theorem choose10_pair_split : choose 4 (List.range 10) =
  pairGroup10_0 ++
  pairGroup10_1 ++
  pairGroup10_2 := by decide +kernel
private theorem allPairGood10_cert : pairBlockGood 10 (choose 4 (List.range 10)) = true := by
  rw [choose10_pair_split]
  simp only [Bool.and_true,pairBlockGood_append,pairGroup10_0_good,pairGroup10_1_good,pairGroup10_2_good]
private theorem atSize10_pair : atSize 10 false = ⟨630,100,true⟩ := by
  rw [pairAtSize_from_block 10 allPairGood10_cert,choose10_pair_split]
  simp only [pairBlockStats_append,pairGroup10_0_stats,pairGroup10_1_stats,pairGroup10_2_stats]
  rfl
private theorem choose11_pair_split : choose 4 (List.range 11) =
  pairGroup11_0 ++
  pairGroup11_1 ++
  pairGroup11_2 ++
  pairGroup11_3 := by decide +kernel
private theorem allPairGood11_cert : pairBlockGood 11 (choose 4 (List.range 11)) = true := by
  rw [choose11_pair_split]
  simp only [Bool.and_true,pairBlockGood_append,pairGroup11_0_good,pairGroup11_1_good,pairGroup11_2_good,pairGroup11_3_good]
private theorem atSize11_pair : atSize 11 false = ⟨990,132,true⟩ := by
  rw [pairAtSize_from_block 11 allPairGood11_cert,choose11_pair_split]
  simp only [pairBlockStats_append,pairGroup11_0_stats,pairGroup11_1_stats,pairGroup11_2_stats,pairGroup11_3_stats]
  rfl
private theorem choose12_pair_split : choose 4 (List.range 12) =
  pairGroup12_0 ++
  pairGroup12_1 ++
  pairGroup12_2 ++
  pairGroup12_3 ++
  pairGroup12_4 ++
  pairGroup12_5 := by decide +kernel
private theorem allPairGood12_cert : pairBlockGood 12 (choose 4 (List.range 12)) = true := by
  rw [choose12_pair_split]
  simp only [Bool.and_true,pairBlockGood_append,pairGroup12_0_good,pairGroup12_1_good,pairGroup12_2_good,pairGroup12_3_good,pairGroup12_4_good,pairGroup12_5_good]
private theorem atSize12_pair : atSize 12 false = ⟨1485,168,true⟩ := by
  rw [pairAtSize_from_block 12 allPairGood12_cert,choose12_pair_split]
  simp only [pairBlockStats_append,pairGroup12_0_stats,pairGroup12_1_stats,pairGroup12_2_stats,pairGroup12_3_stats,pairGroup12_4_stats,pairGroup12_5_stats]
  rfl

private theorem through12_range : (List.range (12+1)).filter (· ≥ 5) = [5,6,7,8,9,10,11,12] := by decide
/-- Exhaustive compressed two-transposition domain: 5 ≤ m ≤ 12. -/
theorem pairs_through_12 : through 12 false = ⟨3858, 560, true⟩ := by
  unfold through
  rw [through12_range]
  simp only [List.foldl_cons,List.foldl_nil,atSize5_pair,atSize6_pair,atSize7_pair,atSize8_pair,atSize9_pair,atSize10_pair,atSize11_pair,atSize12_pair]
  rfl

#print axioms pairs_through_12
#print axioms triples_through_10
#print pairs_through_12
#print triples_through_10

/-- Rank-two forced equalities on four positions prevent four distinct ports. -/
theorem pair_m4_excluded : atSize 4 false = ⟨3, 0, true⟩ := by decide
theorem triple_m4_excluded : atSize 4 true = ⟨8, 0, true⟩ := by decide
#print axioms pair_m4_excluded
#print axioms triple_m4_excluded

end Bgs.FourCutKernel
