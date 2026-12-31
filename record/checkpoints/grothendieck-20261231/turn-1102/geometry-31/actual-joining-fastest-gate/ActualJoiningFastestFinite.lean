import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

-- The bounded-factor conditional density identity retains one inverse factor, not two.
theorem conditional_density_product (a b g : ℝ) (hg : g ≠ 0) : g*(a/g)*(b/g)=a*b/g := by field_simp

-- Combined expansion product under balanced initial squares (positive sqrt handled analytically).
theorem balanced_square (h a b r : ℝ) (ha : a ≠ 0) (hr : r ≠ 0) (hbal : r*a=h*b) : r*a*a=h*a*b ∧ (h*h/r)*b*b=h*a*b := by
  constructor
  · calc
      r*a*a = (r*a)*a := by ring
      _ = (h*b)*a := by rw [hbal]
      _ = h*a*b := by ring
  · field_simp
    calc
      h^2*b^2 = (h*b)*(h*b) := by ring
      _ = (h*b)*(r*a) := by rw [hbal]
      _ = h*r*b*a := by ring

-- Winning margin after replacing two typical centered blocks and two original tails.
theorem edited_gap (d M n k a b : ℝ) (hn : 0 ≤ n) (h1 : a ≥ k*d-2*M*n-2*n) (h2 : k*d ≥ (2*M+7)*n) (h3 : b ≥ a-2*n) : b ≥ 3*n := by nlinarith

#print axioms conditional_density_product
#print axioms balanced_square
#print axioms edited_gap
