import Lean

/-! Finite integer comparisons only. Not a formalization of the
Weyl character identity, the chronological estimate, or the quantum theorem. -/
namespace BGS.Native41PowerFiniteWindow

theorem determinant_lift : (82 : Int) * 82 - 116 * 58 = -4 := by decide

theorem canonical_clock_sum :
    (14400 : Nat) + 78400 + 46656 + 3136 = 142592 := by decide

theorem canonical_gap_cleared :
    (20 : Nat) * 6724 * 100^2 < 142592 * 99^2 := by decide

theorem last_level_small_enough :
    (8 : Nat) * 41^50 < 36 * 10^80 := by decide

theorem smooth_tax_cleared :
    ((1500 : Nat) * 3^18)^2 < 41^25 := by decide

theorem smooth_gap_cleared :
    (3 : Nat) * 815^2 < 1500^2 := by decide

end BGS.Native41PowerFiniteWindow
