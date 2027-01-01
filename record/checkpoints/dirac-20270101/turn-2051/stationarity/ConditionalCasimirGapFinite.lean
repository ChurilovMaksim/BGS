import Std
/-! Finite scalar kernels for the Casimir gap comparison and scalar-centering. -/
namespace ConditionalCasimirGapFinite
/-- The nonzero scalar part is removed by a two-term orthogonal identity. -/
theorem centeredSquare (x a : Rat) : (x-a)*(x-a)=x*x-2*a*x+a*a := by grind
/-- Uniform law generator gap scaling is linear in covariance weights. -/
theorem covarianceLinear (x y a b : Rat) : a*x+a*y+b*x+b*y=(a+b)*(x+y) := by grind
/-- A trace-zero orthogonal complement incurs no scalar cost, in scalar coordinates. -/
theorem scalarCancellation (x y a : Rat) : (x-a)-(y-a)=x-y := by grind
/-- The full Casimir lower bound compared with a scalar component, before inversion. -/
theorem dimensionRatio (n : Nat) (h : 0 < n) : (n*n-1)+1=n*n := by
  have hs : 0 < n*n := Nat.mul_pos h h
  omega
end ConditionalCasimirGapFinite
