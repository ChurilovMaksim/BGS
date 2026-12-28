import Mathlib
/-! Exact finite arithmetic and norm-loss identities behind native Green
observability. No physical long-time singular-value theorem is formalized. -/
namespace Bgs.NativeGreenSurvivalFinite
theorem cat_integral_inverse (x y : ℤ) :
    3*(3*x+2*y)-2*(4*x+3*y)=x ∧
    -4*(3*x+2*y)+3*(4*x+3*y)=y := by constructor <;> ring
theorem loss_telescope (a b c : ℝ) :
    a^2-c^2=(a^2-b^2)+(b^2-c^2) := by ring
theorem loss_absorption (a b c : ℝ) (hab : b ≤ a) (hbc : c ≤ b) :
    0 ≤ a-c := by linarith
theorem exact_norm_survivor (a b c : ℝ) (ha : b ≤ a) (hb : c ≤ b) (h : a=c) :
    a=b ∧ b=c := by constructor <;> linarith
theorem tooth_square_bound (g d : ℝ) (hg : 0 ≤ g) (hd : 0 ≤ d) :
    g^2 ≤ d*g+max (g^2-d^2) 0 := by
  rcases le_total g d with h|h
  · have hg' := mul_le_mul_of_nonneg_left h hg
    linarith [le_max_right (g^2-d^2) (0:ℝ)]
  · have hq : d^2 ≤ d*g := by nlinarith
    have hm := le_max_left (g^2-d^2) (0:ℝ)
    linarith
theorem two_point_displacement (a b c d : ℝ) :
    |(b-a)-(d-c)| ≤ |b-d|+|a-c| := by
  calc
    |(b-a)-(d-c)| = |(b-d)-(a-c)| := by congr 1 <;> ring
    _ ≤ _ := by
      rw [sub_eq_add_neg]
      simpa only [abs_neg] using abs_add_le (b-d) (-(a-c))
#print axioms cat_integral_inverse
#print axioms loss_telescope
#print axioms loss_absorption
#print axioms exact_norm_survivor
#print axioms tooth_square_bound
#print axioms two_point_displacement
end Bgs.NativeGreenSurvivalFinite
