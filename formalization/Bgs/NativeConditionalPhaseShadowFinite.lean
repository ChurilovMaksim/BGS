import Std
import Std.Tactic

/-! Finite algebraic guards for the native conditional-phase/shadow theorem:
shared-index probability algebra, rare-event imprimitive deletion exponent,
and a pair-index count. The Gibbs, Fourier, phase-discrepancy and analytic
limits are not formalized. -/
namespace Bgs.NativeConditionalPhaseShadowFinite

/-- Deleting an imprimitive endpoint on a rare shadow event costs the
additional conditional matching exponent a, not the bare marginal cost P. -/
theorem rareEventImprimitiveExponent (P a m l : Rat)
    (hl : 0 ≤ l) (hlm : l ≤ m) :
    -P*m+(2*P-a)*l ≤ -(min P (a-P))*m := by
  by_cases h : a-P ≤ P
  · have hb : 0 ≤ 2*P-a := by grind
    have hc := Rat.mul_le_mul_of_nonneg_left hlm hb
    have hmin : min P (a-P) = a-P := by grind
    rw [hmin]
    grind
  · have hb : 0 ≤ a-2*P := by grind
    have hc := Rat.mul_nonneg hb hl
    have hmin : min P (a-P) = P := by grind
    rw [hmin]
    grind

/-- For nonnegative probability masses a=max(p_w), s2=sum p_w^2,
s3=sum p_w^3, the elementary maximum/square bounds yield s3^2≤s2^3.
This is the algebraic shared-index control without a Gaussian premise. -/
theorem collisionThirdSquareBound (s2 s3 a : Rat)
    (hs : 0 ≤ s2) (ht : 0 ≤ s3) (ha : 0 ≤ a)
    (hm : s3 ≤ a*s2) (h2 : a*a ≤ s2) :
    s3*s3 ≤ s2*s2*s2 := by
  have hw : 0 ≤ a*s2 := Rat.mul_nonneg ha hs
  have h1 := Rat.mul_le_mul_of_nonneg_right hm ht
  have h2a := Rat.mul_le_mul_of_nonneg_left hm hw
  have h3 := Rat.mul_le_mul_of_nonneg_right h2 (Rat.mul_nonneg hs hs)
  grind

/-- The diagonal, one-shared-index and disjoint-index classes exhaust
the ordered pairs of K-by-K block comparisons. -/
theorem pairComparisonCount (K : Int) :
    K^2 + 2*K^2*(K-1) + K^2*(K-1)^2 = K^4 := by grind

#print axioms rareEventImprimitiveExponent
#print axioms collisionThirdSquareBound
#print axioms pairComparisonCount
end Bgs.NativeConditionalPhaseShadowFinite
