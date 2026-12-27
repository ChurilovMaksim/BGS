import Std
/-! Exact elementary arithmetic constituents of the raw-record ℓ² mass law.
No formalization of the asymptotic positive or signed trace gap. -/
namespace Bgs.NativeRawOffsetRecordMassFinite

/-- Scalar/traceless decomposition of the equal-offset dimension, with
subtraction cleared on the total dimension. -/
theorem fullFoldRankFinite :
  ∀ m : Fin 64, 1+2*m.val+(m.val^2+m.val*(m.val+1)^2)=(m.val+1)^3 := by decide

/-- Real and imaginary energy decomposition of a complex square. -/
theorem realEnergy (a b : Int) :
  a*a + b*b + (a*a - b*b) = 2*(a*a) := by omega
theorem imagEnergy (a b : Int) :
  a*a + b*b - (a*a - b*b) = 2*(b*b) := by omega

/-- The extra repeat exponent in the squared budget is nonnegative. -/
theorem repeatExponent (d ell k : Nat) : d+ell*(k-2)≥d := by omega

end Bgs.NativeRawOffsetRecordMassFinite
