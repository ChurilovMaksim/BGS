import Mathlib
/-! Bounded real algebra for the complex-strip positivity and product continuity.
The holomorphic expectation and uniqueness arguments remain analytic. -/
namespace Bgs.PositiveRatioOpenProbeFinite

theorem stripA (u v : ℝ) (_hu : 0 < u) (hv : |v| < u) :
    0 < u + v ∧ 0 < u - v := by
  have h := abs_lt.mp hv
  constructor <;> linarith

theorem reciprocalRealPositive (a b : ℝ) (ha : 0 < a) :
    0 < a/(a^2+b^2) := by positivity

theorem cauchyStripPositive (u v x : ℝ) (hu : 0 < u) (hv : |v| < u) :
    0 < (u+v)/((u+v)^2+x^2) + (u-v)/((u-v)^2+x^2) := by
  obtain ⟨hp,hm⟩ := stripA u v hu hv
  exact add_pos (reciprocalRealPositive _ _ hp) (reciprocalRealPositive _ _ hm)

theorem cauchyCombinedNumerator (u v x : ℝ) :
    (u+v)*((u-v)^2+x^2) + (u-v)*((u+v)^2+x^2)
      = 2*u*(u^2-v^2+x^2) := by ring

theorem boundedPairTelescoping (a b c d : ℝ)
    (ha : |a| ≤ 1) (hd : |d| ≤ 1) :
    |a*b-c*d| ≤ |b-d|+|a-c| := by
  calc
    |a*b-c*d| = |a*(b-d)+(a-c)*d| := by ring_nf
    _ ≤ |a*(b-d)|+|(a-c)*d| := abs_add_le _ _
    _ = |a| * |b-d| + |a-c| * |d| := by rw [abs_mul, abs_mul]
    _ ≤ |b-d|+|a-c| := by
      have h₁ := mul_le_mul_of_nonneg_right ha (abs_nonneg (b-d))
      have h₂ := mul_le_mul_of_nonneg_left hd (abs_nonneg (a-c))
      linarith

#print axioms stripA
#print axioms reciprocalRealPositive
#print axioms cauchyStripPositive
#print axioms cauchyCombinedNumerator
#print axioms boundedPairTelescoping
end Bgs.PositiveRatioOpenProbeFinite
