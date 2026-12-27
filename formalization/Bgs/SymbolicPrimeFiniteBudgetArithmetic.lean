import Std
import Std.Tactic

/-! Narrow norm-polynomial coefficient uniqueness arithmetic. The Gauss
valuation, integrality, unramified extension and coefficient bounds are
proved in the mathematical text, not formalized here. -/
namespace Bgs.SymbolicPrimeFiniteBudgetArithmetic

theorem boundedDivisibleZero (n : Int) (P : Nat)
    (hdiv : (P : Int) ∣ n) (hbound : n.natAbs < P) : n = 0 := by
  obtain ⟨k,hk⟩ := hdiv
  rw [hk, Int.natAbs_mul] at hbound
  simp at hbound
  by_cases hk0 : k = 0
  · simp [hk,hk0]
  · have hpos : 1 ≤ k.natAbs := by omega
    have hmul := Nat.mul_le_mul_left P hpos
    omega

/-- The example in Q(sqrt2) at p=7: a single zero residue of sqrt2-3
can yield degree-one norm divisibility, whereas the constant 7 has
both zero residues and degree-two norm divisibility. -/
theorem singleVsAllNorm :
    ((3 : Int)^2-2) % 7 = 0 ∧ ((3 : Int)^2-2) % 49 ≠ 0 ∧
      ((7 : Int)^2) % 49 = 0 := by decide

/-- Clearing degree powers retains any strictly sufficient product budget. -/
theorem exponentBudget (P B d : Nat) (h : 2*B < P) (hd : 0 < d) :
    (2*B)^d < P^d := Nat.pow_lt_pow_left h (Nat.ne_of_gt hd)

#print axioms boundedDivisibleZero
#print axioms singleVsAllNorm
#print axioms exponentBudget
end Bgs.SymbolicPrimeFiniteBudgetArithmetic
