import Lean.Elab.Tactic.Omega

/-! Finite and integer arithmetic guards for a clock-and-shift Lie estimate.
Not a formalization of Gram integration, Haar averaging, or the dynamical limit. -/
namespace Bgs.PolynomialLieCoercivity

theorem midpoint_not_an_integer_multiple (j k p : Int) :
    2*j+2*k+3 ≠ 2*p := by omega

theorem midpoint_uniform_separation (j k p : Int) :
    2*j+2*k+3 - 2*p ≤ -1 ∨ 1 ≤ 2*j+2*k+3 - 2*p := by omega

theorem gram_off_diagonal_budget (N : Nat) :
    2*(N-1) ≤ 2*N := by omega

theorem clock_budget (N : Nat) : N^20 = N^18*N^2 := by
  rw [← Nat.pow_add]

end Bgs.PolynomialLieCoercivity
#print axioms Bgs.PolynomialLieCoercivity.midpoint_not_an_integer_multiple
#print axioms Bgs.PolynomialLieCoercivity.midpoint_uniform_separation
#print axioms Bgs.PolynomialLieCoercivity.gram_off_diagonal_budget
#print axioms Bgs.PolynomialLieCoercivity.clock_budget
