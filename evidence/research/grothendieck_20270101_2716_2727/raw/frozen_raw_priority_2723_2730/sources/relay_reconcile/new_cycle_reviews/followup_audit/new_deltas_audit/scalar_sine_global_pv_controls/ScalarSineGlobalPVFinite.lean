import Lean
/-! Bounded rational kernel algebra and scale estimates only.
No formalization of Poisson convolution, complex holomorphy, canonical PV,
point processes, Chernoff concentration, or BGS universality. -/
namespace Bgs.ScalarSineGlobalPVFinite

theorem kernelDifference (b r x : Rat)
    (hb : b*b+x*x ≠ 0) (hr : r*r+x*x ≠ 0) :
    x/(b*b+x*x) - x/(r*r+x*x) =
      (r*r-b*b)*x/((b*b+x*x)*(r*r+x*x)) := by grind

theorem positiveEnvelope (b x : Rat) (_hb : 0 < b) (_hx : 0 ≤ x)
    (hs : 0 ≤ (x-b)*(x-b)) : 2*b*x ≤ b*b+x*x := by grind

theorem radiusEnvelope (r x A : Rat) (hA : 1 ≤ A) (hr : 1 ≤ A*r*r)
    (hx : 0 ≤ x*x) : 1+x*x ≤ A*(r*r+x*x) := by
  have hxA := Rat.mul_le_mul_of_nonneg_right hA hx
  grind

theorem derivativeKernelEquality (r x : Rat) (_hr : r*r+x*x ≠ 0) :
    (-2*r*x)/((r*r+x*x)*(r*r+x*x)) =
      (-2*r*x)/(r*r+x*x)^2 := by grind

theorem broadScaleCoefficient (q A B : Rat) (hq : 1 ≤ q)
    (hA : 0 ≤ A) (_hB : 0 ≤ B) :
    A+B*q ≤ (A+B)*q := by
  have hqA := Rat.mul_le_mul_of_nonneg_right hq hA
  grind

theorem chordCenteringAlgebra (m z y : Rat) (_hm : m ≠ 0) :
    (z-1)/m-y/m = (z-1-y)/m := by grind

#print axioms kernelDifference
#print axioms positiveEnvelope
#print axioms radiusEnvelope
#print axioms derivativeKernelEquality
#print axioms broadScaleCoefficient
#print axioms chordCenteringAlgebra
end Bgs.ScalarSineGlobalPVFinite
