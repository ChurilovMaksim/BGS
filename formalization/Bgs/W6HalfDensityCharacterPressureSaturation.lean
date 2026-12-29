import Lean

/-! Finite algebraic controls for the backwards trace recurrence and its
coefficient budget. Cauchy estimates, the analytic determinant logarithm,
pressure and native signed repeats remain external. -/
namespace Bgs.W6HalfDensityCharacterPressureSaturation

theorem windowEndpoints (M N j : Nat) (_hN : 0 < N) (hj : j < N) :
    M ≤ M+N-1-j ∧ M+N-1-j < M+N := by omega

theorem reverseTerminal (M N : Nat) : (M+N-1)-(M+N-1) = 0 := by omega

theorem twoTermNumerator (c0 c1 q0 q1 s0 s1 : Rat)
    (_h0 : s0 = c0*q0) (h1 : s1 = c0*q1+c1*q0) :
    s1-c1*q0 = c0*q1 := by grind

theorem budgetRearrangement (n e b r : Rat)
    (_hn : 0 < n) (_hb : 0 < b) (hi : n*r ≤ n*n*e*b) :
    n*r ≤ n*(n*e*b) := by grind

theorem selectedErrorBudget (full err primitive lo : Rat)
    (h1 : full = primitive + err) (h2 : lo ≤ full) (h3 : err ≤ lo/2) :
    lo/2 ≤ primitive := by grind

end Bgs.W6HalfDensityCharacterPressureSaturation
