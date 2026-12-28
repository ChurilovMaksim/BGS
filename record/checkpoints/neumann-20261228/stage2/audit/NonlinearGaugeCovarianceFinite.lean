import Lean

/-! Finite scalar kernels for the nonlinear common-mark gauge bounds. The
  actual native gap, HC modulus contraction, singular subspace average,
  spectral Rouché step and distributional statements are not formalized. -/
namespace Bgs.NonlinearGaugeCovarianceFinite

/-- The gap lower bound in the two-time absolute-value argument. Variables
    a and b are the means of nonnegative normalized diagonals. -/
theorem varianceIdentity (a b t : Rat) :
  2-2*a*b-t*(2-a*a-b*b)=(1-t)*(2-a*a-b*b)+(a-b)*(a-b) := by grind

/-- Some unit vector in a two-dimensional diagonal subspace has mean
    modulus squared at most 8/9: this checks the consequent coefficient. -/
theorem singularGap (s t a2 : Rat) (h1 : 9*a2≤8) (ht : 0≤1-t)
  (h2 : (1-t)*(1-a2)≤4*(1-s)) : 36*s≤35+t := by
  have h : (1-t)*(8-9*a2)≥0 := Rat.mul_nonneg ht (by grind)
  grind

/-- Squared distance to a phase vector is 2(1-a), bounded by twice
    the variance for a mean in [0,1]. -/
theorem polarVariance (a : Rat) (h0 : 0≤a) (h1 : a≤1) : 2*(1-a)≤2*(1-a*a) := by
  have h : 0≤a*(1-a) := Rat.mul_nonneg h0 (by grind)
  grind

/-- The minmax step converting overlap with a top right singular vector
    to a uniform contraction on the orthogonal complement of the trial. -/
theorem complementGap (q2 e2 d2 : Rat) (h : (1-q2)*(1-e2)≤d2) :
  q2+(1-q2)*(1-e2)≤q2+d2 := by grind

/-- The squared offdiag block norm is bounded by the squared alignment cost. -/
theorem scalarBlock (d2 : Rat) :
  1-(1-d2/2)*(1-d2/2)≤d2 := by
  have h : 0≤d2*d2 := by by_cases h : 0≤d2; exact Rat.mul_nonneg h h; have hp := Rat.mul_nonneg (a := -d2) (b := -d2) (by grind) (by grind); grind
  grind

end Bgs.NonlinearGaugeCovarianceFinite
