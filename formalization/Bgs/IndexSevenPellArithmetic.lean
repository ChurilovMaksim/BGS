import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Finite arithmetic in the index-seven void and leakage certificates.
The unitary spectral and determinant arguments are not mechanized here. -/

namespace Bgs.IndexSevenPellArithmetic

theorem midpointParity (l k : ℤ) :
    (3 * l + 2 * k) * (l + 3 * k) - l * k - l =
      2 * (l * (l - 1) + l * k * 5 + 3 * k * k) + l * l + l := by
  ring

theorem midpointSign (l k : ℤ) :
    2 ∣ (3 * l + 2 * k) * (l + 3 * k) - l * k - l := by
  have h : (l * (l + 1)) % 2 = 0 := by
    rcases Int.emod_two_eq_zero_or_one l with h | h <;>
      rw [Int.mul_emod, Int.add_emod, h] <;> norm_num
  rw [midpointParity]
  have h' : 2 ∣ l * (l + 1) := Int.dvd_of_emod_eq_zero h
  have eq : l * l + l = l * (l + 1) := by ring
  rw [add_assoc, eq]
  obtain ⟨a, ha⟩ := h'
  rw [ha]
  exact ⟨l * (l - 1) + l * k * 5 + 3 * k * k + a, by ring⟩

theorem spectralRounding :
    (2 * (6283 / 2000 : ℚ) * (4 / 25)) ^ 2 * (111 / 112) > 1 := by
  norm_num

theorem mixedGap :
    (26457 / 10000 : ℚ)^2 < 7 ∧
    1 - 1 / (51799 / 15625 : ℚ) - (2 / 5)^3 -
      6 / 35 - (24 / 25) / (26457 / 10000) > 1 / 10 := by
  norm_num

theorem r205VoidRounding :
    (1473 / 100000 : ℚ) * (2743 / 100) +
        (1473 / 100000)^2 * (3153 / 2) < 747 / 1000 ∧
    (1 - (747 / 1000 : ℚ)^2 / 2) * (999 / 1000) / 2 > 36 / 100 := by
  norm_num

theorem r205GroupedRounding :
    (1473 / 100000 : ℚ) * (2743 / 100) +
        (1473 / 100000)^2 * (346 / 2) < 442 / 1000 ∧
    1 - (34 / 100 : ℚ) - 1 / 10000 -
        (442 / 1000)^2 / (2 * (516 / 1000)) > 47 / 100 := by
  norm_num

end Bgs.IndexSevenPellArithmetic

#print axioms Bgs.IndexSevenPellArithmetic.midpointSign
#print axioms Bgs.IndexSevenPellArithmetic.spectralRounding
#print axioms Bgs.IndexSevenPellArithmetic.mixedGap

#print axioms Bgs.IndexSevenPellArithmetic.r205VoidRounding

#print axioms Bgs.IndexSevenPellArithmetic.r205GroupedRounding
