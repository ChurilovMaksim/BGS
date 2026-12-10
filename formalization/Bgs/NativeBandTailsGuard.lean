import Mathlib.Data.Int.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Bgs.NativeBandTails

theorem finite_five_alphabet (i : Fin 9) :
    ((i.val : ℤ)-4)%5=0 → (i.val : ℤ)-4=0 := by
  revert i
  decide

theorem finite_eight_alphabet (i : Fin 15) :
    ((i.val : ℤ)-7)%8=0 → (i.val : ℤ)-7=0 := by
  revert i
  decide

theorem energy_from_root_bound (x y e : ℝ) (hx : |x-y|≤e) :
    |x^2-y^2|≤e*(2*|y|+e) := by
  have he : 0 ≤ e := le_trans (abs_nonneg _) hx
  have hs : |x+y| ≤ 2*|y|+e := calc
    |x+y| = |(x-y)+2*y| := by congr 1; ring
    _ ≤ |x-y|+|2*y| := abs_add_le _ _
    _ ≤ 2*|y|+e := by rw [abs_mul, abs_of_nonneg (by norm_num : (0:ℝ)≤2)]; linarith
  calc
    |x^2-y^2| = |(x-y)*(x+y)| := by congr 1; ring
    _ = |x-y| * |x+y| := abs_mul _ _
    _ ≤ e*(2*|y|+e) := mul_le_mul hx hs (abs_nonneg _) he

#print axioms finite_five_alphabet
#print axioms finite_eight_alphabet
#print axioms energy_from_root_bound
end Bgs.NativeBandTails
