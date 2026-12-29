import Std
/-! Exact dyadic output coverage; unlike the unary prefix path, all finite subsets are used. -/
namespace Bgs.W6BinaryVectorSteering

def binaryReach : Nat → Nat → Prop
 | 0, n => n=0
 | k+1, n => binaryReach k n ∨ ∃ h, binaryReach k h ∧ n=2^k+h

theorem allDyadic (k n : Nat) : binaryReach k n ↔ n<2^k := by
  induction k generalizing n with
  | zero => simp [binaryReach]
  | succ k ih =>
    simp only [binaryReach,Nat.pow_succ,ih]
    constructor
    · intro h
      rcases h with ha | ⟨t,ht,hn⟩ <;> omega
    · intro h
      by_cases hh : n<2^k
      · exact Or.inl hh
      · exact Or.inr ⟨n-2^k,by omega,by omega⟩

theorem jointReach (k a b : Nat) :
    binaryReach k a ∧ binaryReach k b ↔ a<2^k ∧ b<2^k := by
  simp [allDyadic]

theorem signedCocycleInverse (a b : Int) (h : a+b=0) : -a=b := by omega

theorem binaryLowerBound (k : Nat) : k+1≤2^k := by
  induction k with
  | zero => decide
  | succ k hk =>
    simp [Nat.pow_succ]
    omega
end Bgs.W6BinaryVectorSteering
#print axioms Bgs.W6BinaryVectorSteering.allDyadic
#print axioms Bgs.W6BinaryVectorSteering.jointReach
#print axioms Bgs.W6BinaryVectorSteering.signedCocycleInverse
#print axioms Bgs.W6BinaryVectorSteering.binaryLowerBound
