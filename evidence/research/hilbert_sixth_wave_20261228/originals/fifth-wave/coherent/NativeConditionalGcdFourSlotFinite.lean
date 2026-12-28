import Std
import Std.Tactic

/-! Finite algebraic guards for the native conditional gcd/four-slot theorem:
periodic carry repetition, balanced signed clock alternatives, and the
summation/conditional-energy algebra. No Gibbs, Fourier analytic, or BGS
theorem is formalized by these finite statements. -/
namespace Bgs.NativeConditionalGcdFourSlotFinite

/-- Count a literal predicate on a repeated finite digit word. -/
theorem repeatedCarryWord {α : Type} (p : α → Bool) (xs : List α) (k : Nat) :
    ((List.replicate k xs).flatten).countP p = k * xs.countP p := by
  induction k with
  | zero => simp
  | succ k ih =>
    simp [List.replicate_succ,List.flatten_cons,List.countP_append,ih,
          Nat.succ_mul,Nat.add_comm]

/-- A nonzero repeated pattern pays at least the repetition count. -/
theorem nonzeroCarryRepeats (k s : Nat) (hs : 1 ≤ s) : k ≤ k*s := by
  have hh := Nat.mul_le_mul_left k hs
  simpa using hh

/-- The nonzero conditional Fourier contribution is removed from the
diagonal once, not separately for every character extension. -/
theorem conditionalDeviation (diag tail upper : Rat)
    (ht : tail ≤ upper) : diag+tail ≤ diag+upper := by grind

/-- One conditional cap, times the averaged companion energy, not the
square of the conditional cap. Explicit scalar pointwise inequality
for nonnegative conditional pair energies. -/
theorem conditionalPairProduct (u v C : Rat) (hv : 0 ≤ v) (hu : u ≤ C) :
    u*v ≤ C*v := Rat.mul_le_mul_of_nonneg_right hu hv

/-- Equal-period opposite-sign collision forces its remaining pair to
have equal clocks under the actual carrier-zero-sum equation. -/
theorem balancedCollisionClock (m n k : Int) (h : m-m+n-k=0) :
    n=k := by omega

/-- Same-sign equal-period collision leaves a nontrivial relation on
the other two clocks (rather than removing the timing equation). -/
theorem unbalancedCollisionClock (m n k : Int) (h : m+m-n-k=0) :
    k=2*m-n := by omega

#print axioms repeatedCarryWord
#print axioms nonzeroCarryRepeats
#print axioms conditionalDeviation
#print axioms conditionalPairProduct
#print axioms balancedCollisionClock
#print axioms unbalancedCollisionClock
end Bgs.NativeConditionalGcdFourSlotFinite
