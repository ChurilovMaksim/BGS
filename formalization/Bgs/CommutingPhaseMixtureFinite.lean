import Mathlib

/-! Finite algebraic guards only; no infinite martingale or weak process theorem formalized. -/
namespace Bgs.CommutingPhaseMixtureFinite

theorem centered_first_derivative (d n : ℝ) (hd : d = 0) : d / n = 0 := by
  simp [hd]

theorem weighted_deficit (a b x y : ℝ) :
    a + b - (a*x + b*y) = a*(1-x) + b*(1-y) := by ring

theorem bounded_support_equality (a b x y : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hx : x ≤ 1) (hy : y ≤ 1) (h : a*x+b*y=a+b) : x=1 ∧ y=1 := by
  have p : 0 ≤ a*(1-x) := mul_nonneg ha.le (sub_nonneg.mpr hx)
  have q : 0 ≤ b*(1-y) := mul_nonneg hb.le (sub_nonneg.mpr hy)
  have e : a*(1-x)+b*(1-y)=0 := by nlinarith [h]
  have e1 : a*(1-x)=0 := by linarith
  have e2 : b*(1-y)=0 := by linarith
  exact ⟨by linarith [(mul_eq_zero.mp e1).resolve_left ha.ne'], by linarith [(mul_eq_zero.mp e2).resolve_left hb.ne']⟩

theorem commute_telescope (A B : ℝ) : A^3-B^3 = (A^2 + A*B + B^2)*(A-B) := by ring

#print axioms centered_first_derivative
#print axioms weighted_deficit
#print axioms bounded_support_equality
#print axioms commute_telescope
end Bgs.CommutingPhaseMixtureFinite
