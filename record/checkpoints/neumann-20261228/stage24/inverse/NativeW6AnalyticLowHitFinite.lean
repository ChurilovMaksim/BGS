import Lean

/-! Scoped finite algebra for the exact low/high soft resolution, matched log
quadratic cancellation and fixed chronological attenuation.  The analytic packet
transfer, Wiener graph ratio, Heisenberg contour and signed asymptotic are not
formalized in this file. -/
namespace Bgs.NativeW6AnalyticLowHitFinite

theorem binaryResolution (b : Rat) : b + (1-b) = 1 := by grind

theorem allTwoBitResolution (a b : Rat) :
    a*b + a*(1-b) + (1-a)*b + (1-a)*(1-b)=1 := by grind

theorem bernoulliStep (a z p : Rat) :
    p*(1-a+z*a) = p*(1-a) + z*(p*a) := by grind

theorem cauchyTilt (a r : Rat) (ha : 0 ≤ a ∧ a ≤ 1) (hr : 0 ≤ r ∧ r ≤ 1) :
    0 ≤ 1-a+r*a ∧ 1-a+r*a ≤ 1 := by
  have h := Rat.mul_nonneg hr.1 ha.1
  have h' := Rat.mul_le_mul_of_nonneg_right hr.2 ha.1
  grind

theorem zeroMatchedCoefficient (x y : Rat) : x*y-(x*y)=0 := by grind

theorem mixedQuadraticLog (x y p q : Rat) :
    -((p*x)*(q*y)+(q*y)*(p*x))/2 = -(p*q*x*y) := by grind

theorem sameShoreQuadraticLog (x z p : Rat) :
    z-(p*x)*(p*x)/2 = z-p*p*x*x/2 := by grind

theorem splitLoadBound (p plus minus lo hi : Nat)
    (hp : plus ≤ p) (hm : minus ≤ p) (hs : lo+hi=plus+minus) :
    lo ≤ 2*p ∧ hi ≤ 2*p := by omega

theorem rerootProduct (a b c z : Rat) :
    (1-a+z*a)*(1-b+z*b)*(1-c+z*c) =
      (1-b+z*b)*(1-c+z*c)*(1-a+z*a) := by grind

end Bgs.NativeW6AnalyticLowHitFinite
