import Std
import Std.Tactic

/-! Exact doubled signed-count primitive arithmetic, seam normalization and
one dyadic tail coefficient balance. Not analytic Poisson smoothing, Weyl
Egorov, Fourier integration, or a native spectral theorem. -/
namespace Bgs.SignedGapPoissonFinite

-- Use twice the odd primitive, avoiding halves. Positive and negative
-- interior jumps are each twice their signed atom mass.
theorem doubledInteriorJumps (before mass : Int) :
    (before + 2 * mass) - before = 2 * mass ∧
      (-before) - (-(before + 2 * mass)) = 2 * mass := by omega

theorem doubledZeroJump (zeroMass : Int) :
    zeroMass - (-zeroMass) = 2 * zeroMass := by omega

-- Even non-antipodal pairs contribute twice the positive-side mass;
-- zero and antipode are fixed points of reflection. Total mass zero
-- implies exactly the antipodal seam jump of the doubled primitive.
theorem doubledAntipodalJump (zeroMass positiveMass antipodeMass : Int)
    (totalZero : zeroMass + 2 * positiveMass + antipodeMass = 0) :
    -(zeroMass + 2 * positiveMass) - (zeroMass + 2 * positiveMass) =
      2 * antipodeMass := by omega

-- With a nonnegative test weight on each arc, absolute signed pairing
-- is bounded by the unsigned total mass on that arc.
theorem signedMassDomination (p q : Nat) :
    p - q ≤ p + q ∧ q - p ≤ p + q := by omega

-- Coefficient denominator balance at the first two dyadic tail scales:
-- (2 R + B)/(2 R)^2 compared with (R+B)/R^2. The cleared
-- numerator is a positive slack, then the same gate can be iterated.
theorem dyadicTailSlack (R B : Nat) :
    (2 * R + B) + (2 * R + 3 * B) = 4 * (R + B) := by omega

theorem dyadicLinearScale (R B : Nat) :
    (2 * R + B) ≤ 2 * (R + B) := by omega

#print axioms doubledInteriorJumps
#print axioms doubledZeroJump
#print axioms doubledAntipodalJump
#print axioms signedMassDomination
#print axioms dyadicTailSlack
#print axioms dyadicLinearScale
end Bgs.SignedGapPoissonFinite
