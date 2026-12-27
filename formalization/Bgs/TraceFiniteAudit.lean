import Mathlib
namespace Bgs.LegacyTraceAudit

-- Finite scalar leaves only; no asymptotic/correlation theorem.
theorem sector_abs (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    abs (abs (x - y) - x) ≤ y := by
  rcases le_total x y with h | h
  · rw [abs_of_nonpos (sub_nonpos.mpr h)]
    rw [abs_le]
    constructor <;> linarith
  · rw [abs_of_nonneg (sub_nonneg.mpr h)]
    rw [show x-y-x = -y by ring, abs_neg, abs_of_nonneg hy]

theorem finite_p239_cubic_count :
    (6 : ℕ)*(34*33*32)+35*34*33=254694 := by norm_num

theorem finite_p239_cubic_lower :
    (225 : ℚ)^3/(239*49)=11390625/11711 := by norm_num

theorem finite_p239_epsilon_coefficient :
    (13 : ℚ)*239^2/25=742573/25 := by norm_num

theorem scalar_cubic_lower_constant :
    (1/4-1/8 : ℝ)^2*(1/8)*(1/2)=1/1024 := by norm_num

theorem channel_gap_case1 (u v gamma : ℝ) (hg : 0 ≤ gamma)
    (h : u ≤ 8*v) :
    gamma/18*(u+v) ≤ gamma/2*v := by
  nlinarith [mul_nonneg hg (sub_nonneg.mpr h)]

theorem channel_gap_case2 (u v : ℝ) (h : 8*v ≤ u) :
    (u+v)/18 ≤ u/16 := by linarith

#print axioms sector_abs
#print axioms finite_p239_cubic_count
#print axioms finite_p239_cubic_lower
#print axioms finite_p239_epsilon_coefficient
#print axioms scalar_cubic_lower_constant
#print axioms channel_gap_case1
#print axioms channel_gap_case2
end Bgs.LegacyTraceAudit
