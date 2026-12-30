import Lean

/-! Finite budget and supporting-line algebra of the two-body canonical cutoff.
The entropy-rank, Gibbs-variance and semiclassical inputs are not formalized here. -/
namespace Bgs.NativeFixedKickChargeCutoff

theorem automaticOneShoreCaps (j k b : Int) (hj : 0 ≤ j) (hk : 0 ≤ k)
    (budget : j+k ≤ b) : j ≤ b ∧ k ≤ b := by omega

theorem subcanonicalPositiveDimensions (j k rate : Int)
    (jpos : 2*j < rate) (kpos : 2*k < rate) (total : rate < 2*(j+k)) :
    0 < rate-2*j ∧ 0 < rate-2*k ∧ (rate-2*j)+(rate-2*k)<rate := by omega

theorem differenceFenchel (t x y j k p q b : Int)
    (plus : t*x-j ≤ p) (minus : -(t*y)-k ≤ q) (budget : j+k ≤ b) :
    t*(x-y) ≤ p+q+b := by
  rw [Int.mul_sub]
  omega

theorem pairedLegendreEquality (t x y j k p q : Int)
    (plus : t*x-j = p) (minus : -(t*y)-k = q) :
    t*(x-y)-(p+q) = j+k := by
  rw [Int.mul_sub]
  omega

theorem upperEndpointUnique (lo hi x y : Int) (hx : x ≤ hi) (hy : lo ≤ y)
    (ends : x-y=hi-lo) : x=hi ∧ y=lo := by omega

theorem thresholdUnique (f : Int → Int) (strict : ∀ x y, x < y → f x < f y)
    (x y : Int) (equal : f x = f y) : x = y := by
  by_cases h : x < y
  · have := strict x y h
    omega
  · by_cases k : y < x
    · have := strict y x k
      omega
    · omega

end Bgs.NativeFixedKickChargeCutoff
#print axioms Bgs.NativeFixedKickChargeCutoff.automaticOneShoreCaps
#print axioms Bgs.NativeFixedKickChargeCutoff.subcanonicalPositiveDimensions
#print axioms Bgs.NativeFixedKickChargeCutoff.differenceFenchel
#print axioms Bgs.NativeFixedKickChargeCutoff.pairedLegendreEquality
#print axioms Bgs.NativeFixedKickChargeCutoff.upperEndpointUnique
#print axioms Bgs.NativeFixedKickChargeCutoff.thresholdUnique
