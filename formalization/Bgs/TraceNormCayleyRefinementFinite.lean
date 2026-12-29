import Lean

/-! Finite algebraic kernels for the adaptive unitary Cayley coordinate
and endpoint smoothing. Analytic trace norm, Fourier bounds and inverse
chart estimates remain in the mathematical proof. -/
namespace Bgs.TraceNormCayleyRefinementFinite

/-- Equality of numerator and denominator squared moduli on the circle
after their common mixed scalar term is written explicitly. -/
theorem mobiusModulusCore (c n x : Int) :
    c*c+n*n-2*(c*n)*x=n*n+c*c-2*(n*c)*x := by
  rw [Int.mul_comm n c]
  omega

/-- The factorization of the exact inverse-resolvent image circle. -/
theorem mobiusDeterminant (c n : Int) :
    c*c-n*n=(c-n)*(c+n) := by
  simp only [Int.sub_mul, Int.mul_add]
  rw [Int.mul_comm n c]
  omega

/-- Numerator identity for the affine resolvent becoming a Mobius map. -/
theorem affineNumerator (c n z : Int) :
    (c*c-n*n)+c*(n*z-c)=n*(c*z-n) := by
  simp only [Int.mul_sub, ← Int.mul_assoc]
  rw [Int.mul_comm n c]
  omega

/-- The square-root and two-thirds smoothing balance exponents can
be cleared to a single denominator six. -/
theorem smoothingExponents (u : Nat) :
    6*u=2*(3*u) ∧ 2*(6*u)=3*(4*u) ∧ 6*u-2*u=4*u := by omega

end Bgs.TraceNormCayleyRefinementFinite

#print axioms Bgs.TraceNormCayleyRefinementFinite.mobiusModulusCore
#print axioms Bgs.TraceNormCayleyRefinementFinite.mobiusDeterminant
#print axioms Bgs.TraceNormCayleyRefinementFinite.affineNumerator
#print axioms Bgs.TraceNormCayleyRefinementFinite.smoothingExponents
