import Lean

namespace NativeCyclicLowEntropyLanguageUnionSignedDeletionFinite

theorem suffixDifference (x y : Int) (hx : x = 0 ∨ x = -1) (hy : y = 0 ∨ y = -1) :
    -1 ≤ x-y ∧ x-y ≤ 1 := by omega

theorem cumulativeStep (p q : Int) :
    p + (-(p-q)) = q := by omega

theorem linearOddCoverBound (k r L : Nat) (h : L > k*r+r) :
    (2*k+1)*r ≤ 2*L := by
  simp only [Nat.add_mul, Nat.mul_assoc, Nat.one_mul]
  omega

theorem linearEvenCoverBound (k r L : Nat) (h : L > k*r+r) :
    (2*k+2)*r ≤ 2*L := by
  simp only [Nat.add_mul, Nat.mul_assoc]
  omega

end NativeCyclicLowEntropyLanguageUnionSignedDeletionFinite
