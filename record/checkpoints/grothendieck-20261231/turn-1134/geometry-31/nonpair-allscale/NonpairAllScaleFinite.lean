import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

-- The actual common structural shift leaves both pairing signs and pair differences fixed.
theorem common_shift_signed (a b c d z : ℝ) : (a+z)-(b+z)-(c+z)+(d+z)=a-b-c+d := by ring

theorem pair_difference_fixed (a b z : ℝ) : (a+z)-(b+z)=a-b := by ring

-- Fixed-fastest strip exponent: a positive margin remains after local box inflation.
theorem strip_exponent_margin (q f eta : ℝ) (hq : 0 < q) (hf : f < q) (he : eta=(q-f)/(4*q)) : f/2 < q*(1/2-eta) := by
  have hq' : q ≠ 0 := ne_of_gt hq
  rw [he]
  field_simp
  linarith

-- The small Weyl core gives a polynomial fixed mark exponent below −1/2.
theorem fixed_mark_power (b : ℝ) (h : 99/100 < b) : 2*(1/5:ℝ)-b< -(1/2:ℝ) := by linarith

-- Balanced squeeze equal terminal spreads (squares or ordinary positive factors).
theorem balanced_box_scale (h a b S : ℝ) (ha : a ≠ 0) (hb : b ≠ 0) (hS : S*S=h*a*b) : (S/a)*(S/b)=h := by field_simp; nlinarith

#print axioms common_shift_signed
#print axioms pair_difference_fixed
#print axioms strip_exponent_margin
#print axioms fixed_mark_power
#print axioms balanced_box_scale
