import Std
import Std.Tactic

namespace Bgs.SharpLogarithmicPositiveAperture
/-- Scalar lower accounting after averaging an identity term and H−1 bounded terms. -/
theorem lower_sum (h n v : Rat) (hh:0<h) (hn:0<n)
    (hv:v≥1-(h-1)/n) : v/h≥1/h-1/n := by
  have hi : 0≤h⁻¹ := by have := Rat.inv_pos.mpr hh; grind
  have ni : 0≤n⁻¹ := by have := Rat.inv_pos.mpr hn; grind
  have hm := Rat.mul_le_mul_of_nonneg_right hv hi
  have hpos := Rat.mul_nonneg ni hi
  have he : (1-(h-1)/n)*h⁻¹ = h⁻¹-n⁻¹+n⁻¹*h⁻¹ := by grind
  have hle : h⁻¹-n⁻¹≤(1-(h-1)/n)*h⁻¹ := by rw [he]; grind
  simpa [Rat.div_def] using Rat.le_trans hle hm

theorem soft_weight_lower (d w l : Rat) (hd:0≤d) (hw:l≤w) : d*l≤d*w :=
    Rat.mul_le_mul_of_nonneg_left hw hd
end Bgs.SharpLogarithmicPositiveAperture
