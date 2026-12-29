import Lean

/-! Exact algebraic kernels for the reciprocal CUE tilt.
These do not formalize Haar representation theory, Gaussian fields, boundary
probability convergence, or any deterministic native claim. -/
namespace Bgs.ReciprocalPalmFinite

/-- Two-sided polynomial products fit the one-row-addition bound when q
reciprocal factors are added. -/
theorem pieriRoom (N q d₁ d₂ : Nat) (h : q+max d₁ d₂ ≤ N) :
    q+d₁ ≤ N ∧ q+d₂ ≤ N := by omega

/-- Coefficient selection in the common angular variable. -/
theorem homogeneity (j k p r : Int) (h : j+p=k+r) : j-k=r-p := by omega

/-- Variance weights for one proper-complex Gaussian coordinate. -/
theorem shiftSquare (x s : Rat) : x*x+2*s*x+s*s=(x+s)*(x+s) := by grind

/-- Elementary weighted tail splitting after multiplying by epsilon:
on x>epsilon, the nonnegative weight x(1-f) dominates epsilon(1-f). -/
theorem tailSplit (x ε f : Rat) (h : ε ≤ x) (h1 : f ≤ 1) :
    ε ≤ ε*f + x*(1-f) := by
   have hmul := Rat.mul_nonneg (show 0 ≤ x-ε by grind) (show 0 ≤ 1-f by grind)
   grind

/-- dyadic radial integral denominator changes only by a factor of four. -/
theorem radialNormalizer (N m : Rat) : (N+2*m)*(N+2*m)=4*(N/2+m)*(N/2+m) := by grind

end Bgs.ReciprocalPalmFinite
