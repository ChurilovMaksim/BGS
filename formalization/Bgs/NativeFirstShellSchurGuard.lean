import Mathlib.Data.Real.Basic
import Mathlib.Tactic

namespace Bgs.NativeFirstShell

theorem fixed_native_hole_schur :
    (-3 / 4 : ℚ) - (1/4)^2 / (-3/2) = -17/24 := by norm_num

theorem marked_block_nonzero (a b c : ℝ)
    (ha : |a| ≤ 1/12) (hb : |b| ≤ 1/12) (hc : c^2 = 1/16) :
    a*b-c^2 ≤ -1/18 := by
  have hab := mul_le_mul ha hb (abs_nonneg b) (by norm_num : (0:ℝ) ≤ 1/12)
  have h := le_abs_self (a*b)
  rw [abs_mul] at h
  nlinarith

theorem marked_geom_count (k : ℕ) : 12*(k+1)+2 = 12*k+14 := by omega

theorem repeat_site_charge (v : ℕ) : 2*(v-1) ≤ v*(v-1) := by
  by_cases h : 2 ≤ v
  · exact Nat.mul_le_mul_right (v-1) h
  · have z : v-1=0 := by omega
    simp [z]

#print axioms fixed_native_hole_schur
#print axioms marked_block_nonzero
#print axioms marked_geom_count
#print axioms repeat_site_charge
end Bgs.NativeFirstShell
