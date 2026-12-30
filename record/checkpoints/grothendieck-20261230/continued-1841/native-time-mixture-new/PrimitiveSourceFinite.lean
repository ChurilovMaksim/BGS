import Lean
/-! Finite real rational algebra for tangent-source ratio and phase Cholesky.
Matrix Cholesky derivative, complex determinant and asymptotic comparisons are
analytic and not claimed formalized. -/
namespace Bgs.PrimitiveSourceFinite

/-- Möbius factor numerator for the tangent source; i is left symbolic. -/
theorem mobiusNumerator (h u i c : Rat) :
  h*u*(1+c)-2*i*(1-c)=(h*u-2*i)+(h*u+2*i)*c := by grind

/-- Cross multiplication verifies the transformed ratio minus-one sign. -/
theorem mobiusCross (h u i z : Rat) (hRelation : z*(2*i-h*u)=2*i+h*u) :
  (h*u-2*i)*z=-(2*i+h*u) := by grind

/-- Half-diagonal projection of a scalar real diagonal. -/
theorem choleskyHalfDiag (a : Rat) : a/2+a/2=a := by grind

/-- The diagonal square norm after half scaling is no greater than before. -/
theorem diagonalContraction (a : Rat) : (a/2)*(a/2)≤a*a := by
  have h : 0≤a*a := by
    by_cases h : 0≤a
    · exact Rat.mul_nonneg h h
    · have h' : 0≤-a := by grind
      have hp := Rat.mul_nonneg h' h'
      grind
  grind

#print axioms mobiusNumerator
#print axioms mobiusCross
#print axioms choleskyHalfDiag
#print axioms diagonalContraction
end Bgs.PrimitiveSourceFinite
