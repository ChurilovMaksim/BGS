import Std
/-! Finite algebraic kernels only, not a proof of native Gibbs correlation
or the exact phase-sensitive W6 asymptotics. -/
namespace Bgs.NativePrimitiveDiagonalDisplacementFourierFinite

/-- Expansion of one two-root real squared Fourier sum. -/
theorem pairSquare (a b : Int) : (a+b)*(a+b)=a*a+b*b+2*(a*b) := by
  simp only [Int.add_mul,Int.mul_add,Int.mul_comm b a]
  omega

/-- Complete reroot mass includes zero lag and m−1 nonzero lags. -/
theorem allLagMass (m z : Nat) (h : 0<m) : (m-1)*z+z=m*z := by
  have hm : m-1+1=m := by omega
  rw [← hm,Nat.add_mul]
  simp

/-- A nonnegative primitive twisted trace square yields the elementary
one-sided signed remainder bound after subtracting the diagonal profile. -/
theorem residualLower (full diag : Int) (hf : 0≤full) : -diag≤full-diag := by omega

end Bgs.NativePrimitiveDiagonalDisplacementFourierFinite
#print axioms Bgs.NativePrimitiveDiagonalDisplacementFourierFinite.pairSquare
#print axioms Bgs.NativePrimitiveDiagonalDisplacementFourierFinite.allLagMass
#print axioms Bgs.NativePrimitiveDiagonalDisplacementFourierFinite.residualLower
