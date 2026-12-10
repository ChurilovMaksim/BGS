import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.SplitIfs

/-! Exact scalar checks in the Wick-span law. No formal probabilistic or
semiclassical assumptions, and no assertion that these lemmas imply the
full physical theorem by themselves. -/
namespace Bgs.EdgeCompressionCrossoverGuard

def cap (x : ℝ) : ℝ := max (1-x) 0

/-- Sorted absolute jump sizes bound the fourth-excess integrand by twice
the smaller jump. This allows dominated convergence with an infinite marginal
first moment and an integrable minimum. -/
theorem excess_integrand_bound {a b : ℝ} (ha : 0 ≤ a) (hab : a ≤ b) :
    |cap b + 2*cap (a+b) - 3*cap a*cap b| ≤ 2*a := by
  by_cases hb : 1 ≤ b
  · have hs : 1 ≤ a+b := by linarith
    simp [cap, max_eq_right (sub_nonpos.mpr hb), max_eq_right (sub_nonpos.mpr hs), ha]
  · have hbn : 0 ≤ 1-b := by linarith
    have han : 0 ≤ 1-a := by linarith
    simp only [cap, max_eq_left hbn, max_eq_left han]
    by_cases h : a+b ≤ 1
    · have hsn : 0 ≤ 1-(a+b) := by linarith
      rw [max_eq_left hsn]
      have hident : 1-b+2*(1-(a+b))-3*(1-a)*(1-b)=a*(1-3*b) := by ring
      rw [hident, abs_mul, abs_of_nonneg ha]
      have hbox : |1-3*b| ≤ 2 := abs_le.mpr ⟨by linarith, by linarith⟩
      calc
        a * |1-3*b| ≤ a * 2 := mul_le_mul_of_nonneg_left hbox ha
        _ = 2*a := by ring
    · have hsn : 1-(a+b) ≤ 0 := by linarith
      rw [max_eq_right hsn]
      have hident : 1-b+2*0-3*(1-a)*(1-b)=(1-b)*(-2+3*a) := by ring
      rw [hident, abs_mul, abs_of_nonneg hbn]
      have hbox : |-2+3*a| ≤ 2 := abs_le.mpr ⟨by linarith, by linarith⟩
      calc
        (1-b) * |-2+3*a| ≤ (1-b)*2 := mul_le_mul_of_nonneg_left hbox hbn
        _ ≤ 2*a := by linarith

/-- The nonnegative cosine-integral identity used for the exact constant
reduces to this elementary real absolute-value identity. -/
theorem min_abs_cosine_kernel (x y : ℝ) :
    min |x| |y| = |x|+|y|-(|x+y|+|x-y|)/2 := by
  simp only [abs_eq_max_neg, max_def, min_def]
  split_ifs <;> linarith

/-- Conservative strict non-Gaussian comparison used at xi<=3/10. -/
theorem small_band_kurtosis {x m₂ m₄ : ℝ} (hx : 0<x)
    (h₂ : (19/20:ℝ)*x ≤ m₂) (h₄ : m₄ ≤ (8/3:ℝ)*x^2) :
    m₄ < 3*m₂^2 := by
  have hh : -m₂ ≤ (19/20:ℝ)*x := by linarith
  have hs : ((19/20:ℝ)*x)^2 ≤ m₂^2 := sq_le_sq' hh h₂
  nlinarith [sq_pos_of_pos hx]

/-- Exact triangular-pair finite correction in the unweighted Gaussian
Hermitian Toeplitz fourth moment. -/
theorem finite_crossing_count (d : ℕ) :
    3*(d^2+2*∑ j ∈ Finset.range d, j^2) = 2*d^3+d := by
  induction d with
  | zero => simp
  | succ d ih =>
    rw [Finset.sum_range_succ]
    nlinarith [ih]

#print axioms excess_integrand_bound
#print axioms min_abs_cosine_kernel
#print axioms small_band_kurtosis
#print axioms finite_crossing_count
end Bgs.EdgeCompressionCrossoverGuard
