import Lean

/-! Exact protected trace-shift and complete-bin Gram arithmetic.
No formalization of physical isolated-tail convergence, multipliers' analytic
comparison, W6 phase bounds, or bin cone estimates is claimed. -/
namespace NativeProtectedBalancedInsertionCompleteBin

theorem protected_trace_shift_gap (v : Int) :
    (4 + 39212 * v) - (4 + 39188 * v) = 24 * v := by
  omega

theorem protected_trace_shift_order (v : Int) (hv : 0 < v) :
    4 + 39188 * v < 4 + 39212 * v := by
  omega

theorem real_square_gram (a b : Int) :
    (a + b) * (a + b) - a * a - b * b = 2 * (a * b) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm b a]
  omega

theorem complex_two_family_gram (ar ai br bi da db : Int) :
    ((ar + br) * (ar + br) + (ai + bi) * (ai + bi)) - (da + db) =
      (ar * ar + ai * ai - da) + (br * br + bi * bi - db) +
        2 * (ar * br + ai * bi) := by
  have hr := real_square_gram ar br
  have hi := real_square_gram ai bi
  omega

theorem residual_pair_gain (z diag lower : Int)
    (hz : 2 * lower ≤ z) (hd : diag ≤ lower) :
    lower ≤ z - diag := by omega

end NativeProtectedBalancedInsertionCompleteBin
