import Mathlib.Tactic

/-! Exact rational normalization of the bare median and cleared finite Cauchy guards.
The physical pressure continuation and the quantum Edgeworth law are not encoded here. -/

namespace Bgs.EdgeScalarQuantileGuard

theorem bare_median_over_pi :
    -(776607 / 400000000 : ℚ) / (6 * (3196587 / 160000 : ℚ)) =
      -(258869 / 15982935000 : ℚ) := by
  norm_num

def cauchyGuard (p : ℕ) : ℚ :=
  (3/50 : ℚ) * p.factorial * (10 : ℚ) ^ (9*p) /
      ((10 : ℚ) ^ 61 - 1)

theorem higher_cumulant_cauchy_guards :
    cauchyGuard 4 < 145 / 10 ^ 27 ∧
    cauchyGuard 5 < 73 / 10 ^ 17 ∧
    cauchyGuard 6 < 44 / 10 ^ 7 := by
  norm_num [cauchyGuard, Nat.factorial_succ]

#print axioms bare_median_over_pi
#print axioms higher_cumulant_cauchy_guards

end Bgs.EdgeScalarQuantileGuard
