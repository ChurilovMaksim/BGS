import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Bgs.NativeReturnBand

theorem scalar_variance_absorption (x a b m : ℝ)
    (h : x^2 ≤ a*m+b*(x+m)) :
    x^2 ≤ 2*(a+b)*m+b^2 := by
  nlinarith [sq_nonneg (x-b)]

#print axioms scalar_variance_absorption
end Bgs.NativeReturnBand
