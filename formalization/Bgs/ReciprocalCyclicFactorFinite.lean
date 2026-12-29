import Lean

/-! Finite algebraic checks for the reciprocal-energy cyclic-factor corollary.
The external tight-cocycle theorem and limiting point process are not formalized. -/
namespace Bgs.ReciprocalCyclicFactorFinite

/-- The centered interval count is additive under adjacent half-open intervals. -/
theorem centeredAdd (n m a b : Rat) :
  (n-a)+(m-b)=(n+m)-(a+b) := by grind

/-- The uniform-origin finite count expectation is obtained by reversing
label and grid-origin summation order. -/
theorem finiteIntensityNumerator (n l q : Nat) : (n*l)*q=(n*q)*l := by grind

/-- On a rational grid of denominator q, integer particle charges contribute
zero to the phase residue. -/
theorem chargeResidue (q n l : Int) : (q*n-l)%q=(-l)%q := by
  have h : q*n-l = (-l)+q*n := by omega
  rw [h,Int.add_emod,Int.mul_emod]
  simp

/-- Half-unit translation always rotates a cyclic period-one factor by −1. -/
theorem halfTranslation (n : Int) : (2*n-1)%2=1 := by omega

/-- The lifted discrepancy for two successive integer-count intervals. -/
theorem scaledCocycleAdd (q n m a b : Int) :
  (q*n-a)+(q*m-b)=q*(n+m)-(a+b) := by grind

end Bgs.ReciprocalCyclicFactorFinite
