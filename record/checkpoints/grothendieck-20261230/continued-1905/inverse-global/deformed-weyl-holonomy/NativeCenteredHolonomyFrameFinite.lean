import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Data.Real.Basic

theorem centered_holonomy_common_clock_det (a b c d : ℤ) :
  (3*a-4*b)*(-2*c+3*d)-(-2*a+3*b)*(3*c-4*d)=a*d-b*c := by ring

theorem centered_holonomy_green_closure (B A : ℝ) (h : B≤A+B/2) : B≤2*A := by linarith

theorem centered_holonomy_variance_floor (a x c : ℝ)
    (ha : 0≤a) (hx : 0≤x) (h1 : x≤a/4+c) (h2 : c≤a/4) :
    a^2-x^2≥3*a^2/4 := by
  have h3 : 0≤a/2-x := by linarith
  have h4 : 0≤a/2+x := by linarith
  nlinarith [mul_nonneg h3 h4]

theorem centered_holonomy_product_error (a b u v e : ℝ)
    (hb : |b|≤1) (hu : |u|≤1) (h1 : |a-u|≤e) (h2 : |b-v|≤e) (he : 0≤e) :
    |a*b-u*v|≤2*e := by
  have h3 : |(a-u)*b|≤e := by
    rw [abs_mul]
    calc
      |a-u| * |b| ≤ e*1 := mul_le_mul h1 hb (abs_nonneg _) he
      _ = e := by ring
  have h4 : |u*(b-v)|≤e := by
    rw [abs_mul]
    calc
      |u| * |b-v| ≤ 1*e := mul_le_mul hu h2 (abs_nonneg _) (by norm_num)
      _ = e := by ring
  have hh : a*b-u*v=(a-u)*b+u*(b-v) := by ring
  rw [hh]
  calc
    |(a-u)*b+u*(b-v)| ≤ |(a-u)*b|+|u*(b-v)| := abs_add_le _ _
    _ ≤ 2*e := by linarith

theorem centered_holonomy_gram_entry_error (x y a b u v e : ℝ)
    (hxy : |x-y|≤e) (hb : |b|≤1) (hu : |u|≤1)
    (h1 : |a-u|≤e) (h2 : |b-v|≤e) (he : 0≤e) :
    |(x-a*b)-(y-u*v)|≤3*e := by
  have h := centered_holonomy_product_error a b u v e hb hu h1 h2 he
  have hh : (x-a*b)-(y-u*v)=(x-y)-(a*b-u*v) := by ring
  rw [hh, sub_eq_add_neg]
  calc
    |(x-y)+ -(a*b-u*v)| ≤ |x-y|+|-(a*b-u*v)| := abs_add_le _ _
    _ ≤ 3*e := by rw [abs_neg]; linarith

#print axioms centered_holonomy_common_clock_det
#print axioms centered_holonomy_green_closure
#print axioms centered_holonomy_variance_floor
#print axioms centered_holonomy_product_error
#print axioms centered_holonomy_gram_entry_error
