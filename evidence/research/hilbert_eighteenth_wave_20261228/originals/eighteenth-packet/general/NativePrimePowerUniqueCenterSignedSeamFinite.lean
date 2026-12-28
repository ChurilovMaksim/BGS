import Std
/-! Narrow matrix-arithmetic, swap dimension and repetition kernels. -/
namespace Bgs.NativePrimePowerUniqueCenterSignedSeamFinite

theorem fifthLiftDet : (82 : Int)*82-58*116= -4 := by decide
theorem splitRoots : ((10:Nat)^2+1)%41=(6*10)%41 ∧
    ((37:Nat)^2+1)%41=(6*37)%41 ∧
    (10:Nat)^5%41=1 ∧ (37:Nat)^5%41=1 := by decide

/-- Scalar kernel rank after extracting a unit matrix. -/
theorem centerExponent (n b : Nat) :
    n-(min n b)+min n b=n := by omega

/-- Swap pairs: one extra copy from diagonal per positive sector. -/
theorem symmetricBalance (positive negative diag : Nat)
    (h : positive=negative+diag) : positive+negative=2*negative+diag := by omega

/-- Half-lag displacement is simultaneously unchanged and negated. -/
theorem halfLagTwoTorsion (v transformed modulus q1 q2 : Int)
    (h1 : transformed-v=modulus*q1)
    (h2 : transformed+v=modulus*q2) :
    2*v=modulus*(q2-q1) := by
  rw [Int.mul_sub]
  omega

/-- Repeated block removes the identical-root diagonal only once. -/
theorem repeatSubtraction (all diag cross : Int)
    (h : all=diag+cross) : cross=all-diag := by omega

end Bgs.NativePrimePowerUniqueCenterSignedSeamFinite
#print axioms Bgs.NativePrimePowerUniqueCenterSignedSeamFinite.fifthLiftDet
#print axioms Bgs.NativePrimePowerUniqueCenterSignedSeamFinite.splitRoots
#print axioms Bgs.NativePrimePowerUniqueCenterSignedSeamFinite.centerExponent
#print axioms Bgs.NativePrimePowerUniqueCenterSignedSeamFinite.symmetricBalance
#print axioms Bgs.NativePrimePowerUniqueCenterSignedSeamFinite.halfLagTwoTorsion
#print axioms Bgs.NativePrimePowerUniqueCenterSignedSeamFinite.repeatSubtraction
