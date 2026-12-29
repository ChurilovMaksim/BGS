import Std
/-! Narrow finite controls, not a formalization of thermodynamic formalism or the BGS limit. -/
namespace Bgs.W6TrueOrbitLevelTwo

def cubeWeight (a b : Nat) : Nat → Nat
  | 0 => 1
  | k+1 => a * cubeWeight a b k + b * cubeWeight a b k

theorem packedCube (a b k : Nat) : cubeWeight a b k = (a+b)^k := by
  induction k with
  | zero => simp [cubeWeight]
  | succ k ih => simp [cubeWeight, ih, Nat.pow_succ, Nat.add_mul, Nat.mul_comm]

theorem properDivisorWeightLoss (n d : Nat) (h : d+d ≤ n) : n ≤ 2*(n-d) := by omega

theorem regularizedTiltBound (eps t2 rate gap : Nat) (h : eps*t2+gap ≤ 2*rate) :
    eps*t2 ≤ 2*rate := by omega

theorem validBranchMass (full bad lower upper : Nat)
    (ht : lower ≤ full) (hb : bad ≤ upper) : lower-upper ≤ full-bad := by omega

theorem pairedShoreMass (a b A B : Nat) (ha : a ≤ A) (hb : b ≤ B) :
    a*b ≤ A*B := Nat.mul_le_mul ha hb

end Bgs.W6TrueOrbitLevelTwo
#print axioms Bgs.W6TrueOrbitLevelTwo.packedCube
#print axioms Bgs.W6TrueOrbitLevelTwo.properDivisorWeightLoss
#print axioms Bgs.W6TrueOrbitLevelTwo.regularizedTiltBound
#print axioms Bgs.W6TrueOrbitLevelTwo.validBranchMass
#print axioms Bgs.W6TrueOrbitLevelTwo.pairedShoreMass
