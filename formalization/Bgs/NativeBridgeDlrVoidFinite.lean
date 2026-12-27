import Mathlib
/-! Narrow finite algebra; not formalization of native dynamics or DLR uniqueness. -/
namespace Bgs.NativeBridgeDlrVoidFinite
theorem paired_variance_bound (x y m : ℝ) :
    (x-y)^2 ≤ 2*((x-m)^2+(y-m)^2) := by
  nlinarith [sq_nonneg (x+y-2*m)]
theorem positive_count_floor (k : ℝ) (hk : 8 ≤ k) :
    k^2 / 16 ≤ (k/4-1)*(k/2) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hk) (show 0 ≤ k by linarith)]
theorem positive_weight_product (w p q : ℝ) (hw : 0 ≤ w) (h1 : p ≤ q) :
    w*p ≤ w*q := mul_le_mul_of_nonneg_left h1 hw
theorem jump_variation (h T : ℝ) (hT : 0 < T) :
    (h+h)/T = 2*h/T := by ring
theorem jump_energy (h T : ℝ) (hT : 0 < T) :
    2*h/(4*T^2) = h/(2*T^2) := by ring
#print axioms paired_variance_bound
#print axioms positive_count_floor
#print axioms positive_weight_product
#print axioms jump_variation
#print axioms jump_energy
end Bgs.NativeBridgeDlrVoidFinite
