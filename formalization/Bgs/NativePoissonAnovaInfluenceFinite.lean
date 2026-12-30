import Mathlib.Tactic

/-! Exact scalar kernels for Poisson-phase ANOVA, mask homogenization and
coarse-density variance.  Native fixed-date compactness, analytic first-return
and Schwarz–Pick arguments remain in the independently audited proof. -/
namespace Bgs.NativePoissonAnovaInfluenceFinite

theorem disk_automorphism_gap (x y : ℚ) :
    (1-x*y)^2-(x-y)^2=(1-x^2)*(1-y^2) := by ring

theorem recession_cross (r t x : ℚ)
    (hx : x ≤ r) (ht : t ≤ 1) :
    (1-r)*(1-t*x) ≤ (1-x)*(1-t*r) := by
  have hh : 0 ≤ (r-x)*(1-t) :=
    mul_nonneg (sub_nonneg.mpr hx) (sub_nonneg.mpr ht)
  nlinarith

theorem finite_return_gap_step (r q rem s : ℚ)
    (hs : rem=(1-r)*s) :
    (1-r)+r*q*((1-r)+r*rem) = (1-r)*(1+r*q+r^2*q*s) := by
  rw [hs]
  ring

theorem singleton_denominator (t x y : ℚ) :
    t^2*(x^2+y^2)-((x-1)^2+y^2)
      =2*x-1-(1-t^2)*(x^2+y^2) := by ring

theorem scalar_mask_ratio (k q v : ℚ)
    (hk : 0 ≤ k) (hkq : k ≤ q) (hv0 : 0 ≤ v) (hv1 : v ≤ 1) :
    0 ≤ k*v ∧ k*v ≤ q := by
  constructor
  · exact mul_nonneg hk hv0
  · calc
      k*v ≤ k*1 := mul_le_mul_of_nonneg_left hv1 hk
      _ = k := mul_one k
      _ ≤ q := hkq

theorem mask_defect_ratio (x y : ℚ) (hx0 : 0 ≤ x) (hx1 : x < 1)
    (hy1 : y ≤ 1) :
    0 ≤ (1-x)/(1-y*x) ∧ (1-x)/(1-y*x) ≤ 1 := by
  have hxy : y*x ≤ x := by
    calc
      y*x ≤ 1*x := mul_le_mul_of_nonneg_right hy1 hx0
      _ = x := one_mul x
  have hp : 0 < 1-y*x := by linarith
  constructor
  · exact div_nonneg (by linarith) hp.le
  · apply (div_le_iff₀ hp).2
    linarith

theorem support_cost (w1 w2 w3 w4 : ℚ) :
    (w1+2*w2+3*w3+4*w4)-(w1+w2+w3+w4)=w2+2*w3+3*w4 := by ring

theorem pair_inclusion (wa wb wab : ℚ) :
    (wa+wab)+(wb+wab)-(wa+wb+wab)=wab := by ring

theorem normalized_variance_scale (n a s d : ℚ) (hn : n ≠ 0) :
    4*n*(a*s^2/(n^2*d))=4*a*s^2/(n*d) := by
  by_cases hd : d=0
  · simp [hd]
  · field_simp

#print axioms disk_automorphism_gap
#print axioms recession_cross
#print axioms finite_return_gap_step
#print axioms singleton_denominator
#print axioms scalar_mask_ratio
#print axioms mask_defect_ratio
#print axioms support_cost
#print axioms pair_inclusion
#print axioms normalized_variance_scale
end Bgs.NativePoissonAnovaInfluenceFinite
