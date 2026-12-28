import Std

/-! Exact finite rank and rational endpoint arithmetic checks for the
signed repeated-half consequence. No formalization of the full trace theorem. -/
namespace Bgs.NativeEqualOffsetPairPeriodicHeisenbergFinite

/-- Cleared normalized classical contradiction budget:
1/32+1/16 is strictly less than 1/2. -/
theorem criticalCutoffMargin : (1+2 : Nat)<16 := by decide
theorem retainedNormMargin : ((64 : Nat)^2-1)*4>64^2 := by decide

/-- Exact folded rank polynomial, checked on a finite range after clearing
the integer subtraction (N here is m+1). -/
theorem foldedRankFinite :
  ∀ m : Fin 64, m.val^2+m.val*(m.val+1)^2+2*(m.val+1)=(m.val+1)^3+1 := by decide

/-- The weighted sum pays one clock factor and the rank-three dimension,
then the pinned N^-2 normalization, leaving polynomial exponent two. -/
theorem weightedDimensionExponent : (1+3-2 : Nat)=2 := by decide
theorem heisenbergEndpointExponent : (3-2 : Nat)=1 := by decide

end Bgs.NativeEqualOffsetPairPeriodicHeisenbergFinite
