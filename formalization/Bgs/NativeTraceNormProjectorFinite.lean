import Lean

/-! Exact finite arithmetic kernels for the integrated trace-norm
microscopic projector reconstruction. Resolvent integration, Schatten
factorization, spectral approximation and actual QE are analytic. -/
namespace Bgs.NativeTraceNormProjectorFinite

/-- Uniform-origin overlap of an interval of width 2R with itself
shifted by a distance at most R is at least R, in integer length units. -/
theorem overlapCore (r d : Int) (h : d≤r) : r≤2*r-d := by omega

/-- The nonzero unnormalized phase-space scale cancels the 1/N
single-label origin average exactly on integer numerators. -/
theorem labelNormalization (n k : Nat) (hn : 0<n) : n*k/n=k := by
  exact Nat.mul_div_right k hn

/-- Shifting one global turn origin (in unfolded integer units) agrees
exactly with shifting the spectrum oppositely relative to that origin. -/
theorem originShift (x t p : Int) : (t+p)-x=t-(x-p) := by omega

/-- Scalar normal resolvent integral denominator expansion. -/
theorem scalarDenominator (n z : Int) : (n+z)*(n+z)-n*n=z*(2*n+z) := by
  simp only [Int.add_mul, Int.mul_add]
  rw [Int.mul_comm n z, ← Int.mul_assoc z 2 n, Int.mul_comm z 2, Int.mul_assoc 2 z n]
  omega

end Bgs.NativeTraceNormProjectorFinite

#print axioms Bgs.NativeTraceNormProjectorFinite.overlapCore
#print axioms Bgs.NativeTraceNormProjectorFinite.labelNormalization
#print axioms Bgs.NativeTraceNormProjectorFinite.originShift
#print axioms Bgs.NativeTraceNormProjectorFinite.scalarDenominator
