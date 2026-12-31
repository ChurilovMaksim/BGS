import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

theorem weighted_step (w d b p a c w' : ℝ) (hp : 0 ≤ p) (hd : 0 ≤ d)
    (hc : 0 ≤ c) (hb : p*d ≤ b) (ha : 2*a ≤ c)
    (h : w' ≤ w+2*a*p*d-c*b) : w' ≤ w := by
  have h1 := mul_le_mul_of_nonneg_right ha (mul_nonneg hp hd)
  have h2 := mul_le_mul_of_nonneg_left hb hc
  nlinarith

theorem tail_exponent (D B J a p : ℝ) (ha : 0 ≤ a*p) (hD : J/2 ≤ D)
    (hB : B ≤ a*p*J/4) : a*p*J/4 ≤ a*p*D-B := by
  have h1 := mul_le_mul_of_nonneg_left hD ha
  nlinarith

#print axioms weighted_step
#print axioms tail_exponent
