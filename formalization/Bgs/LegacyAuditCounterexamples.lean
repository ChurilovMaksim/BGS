import Mathlib.Tactic

/-! Exact rational/integer guards for historical proof corrections.
These do not formalize the operator, Bessel expectation, Gaussian,
or asymptotic mathematical arguments. -/
namespace Bgs.LegacyAuditCounterexamples

/-- TRACE-129: the single-mode fourth-order difference depends not only
on the permutation excess but also on the second pseudo-moment. -/
theorem quartic_coefficient (m excess pseudo : ℚ) :
    (2 * (2*m^2-m+excess) + 4*m^2 + 2*pseudo)/4 - 2*m^2 =
      (excess-m+pseudo)/2 := by ring

theorem zero_excess_single_mode :
    ((0 : ℚ)-3+0)/2 = -(3/2) := by norm_num

theorem two_exact_full_mode_signs :
    0 < (39661731 : ℚ)/409600000000 ∧
    -(2637177771 : ℚ)/16384000000 < 0 := by norm_num

/-- TRACE-131: S=[[2,1],[1,1]] gives det(S^2-I)=-5, so the
nonidentity square is not separated from I by an invertible difference
modulo 5. Cyclicity, not this determinant, proves the needed orbit fact. -/
theorem ramified_difference_det :
    (5-1 : ℤ)*(2-1)-3*3 = -5 := by norm_num

/-- TRACE-134: unguarded analytic geometric sum yields a negative
right-hand side in the explicit scalar parameter example. -/
theorem unguarded_revival_rhs :
    let w : ℚ := (2 : ℚ)^3/(1-2)
    5*2*3^4+2^5+((1+w)^5-1) = -15966 := by norm_num

/-- The same denominator is positive inside the required finite bound. -/
theorem positive_geometric_denominator (q : ℝ) (h : q < 1) :
    0 < 1-q := by linarith

end Bgs.LegacyAuditCounterexamples
