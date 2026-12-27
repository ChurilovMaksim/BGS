import Std
import Std.Tactic

/-! Exact integer arithmetic kernels for the enlarged native weak-strength
Heisenberg corridor. This is not a formalization of the bounded-operator
commutator, Lie--Trotter bound, orbit arithmetic or asymptotic theorem. -/
namespace Bgs.HeisenbergCollectiveCommutatorFinite

/-- An integer margin proxy for X r^7 = o(sqrt N). -/
theorem degreeMargin (u X r N : Nat) (hX : 1 ≤ X) (h : u*(X*r^7)^2 ≤ N) :
    u*r^14 ≤ N := by
  have hx := Nat.mul_le_mul_right (r^7) hX
  have hp := Nat.pow_le_pow_left hx 2
  have hr : r^14 ≤ (X*r^7)^2 := by
    calc
      r^14 = (r^7)^2 := by grind
      _ = (1*r^7)^2 := by simp
      _ ≤ (X*r^7)^2 := hp
  exact Nat.le_trans (Nat.mul_le_mul_left u hr) h

/-- The example gamma=1/17 and u=1/16, clearing denominators. -/
theorem exampleMargin : 16 < 17 ∧ 17 + 7*16 < 136 ∧ 17 + 5*16 < 136 := by decide

/-- Rational exponent checks, each with positive denominators cleared. -/
theorem arithmeticMargin : 2*6 < 14 ∧ 4*2 < 14 ∧
    6 + 1 = 7 ∧ 8*2 = 16 := by decide

/-- The collective product commutator triangle bound uses four terms. -/
theorem collectiveTermCount (r : Nat) :
    4*((2*r)*(4*r)*(2*r)) = 64*r^3 := by grind

#print axioms degreeMargin
#print axioms exampleMargin
#print axioms arithmeticMargin
#print axioms collectiveTermCount
end Bgs.HeisenbergCollectiveCommutatorFinite
