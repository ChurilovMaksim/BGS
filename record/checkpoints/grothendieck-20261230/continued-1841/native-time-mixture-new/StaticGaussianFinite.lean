import Lean
/-! Finite rational algebra for curvature-corrected Gaussian comparison.
The stochastic Dyson coupling, analytic Taylor remainders and matrix norm/minmax
arguments are not formalized here. -/
namespace Bgs.StaticGaussianFinite

/-- The two Taylor polynomials cancel to fourth order after the centered OU correction. -/
theorem cotTaylorNumerator (r : Rat) :
  (1-r*r/8+r*r*r*r/384) - (1-r*r/12)*(1-r*r/24+r*r*r*r/1920) =
  -r*r*r*r/720+r*r*r*r*r*r/23040 := by grind

/-- Linear OU damping is dissipative at a maximal centered difference. -/
theorem maxDamping (d mean : Rat) (h : mean ≤ d) : -(d-mean)/12 ≤ 0 := by grind

/-- At the minimal centered difference, damping has the reverse sign. -/
theorem minDamping (d mean : Rat) (h : d ≤ mean) : 0 ≤ -(d-mean)/12 := by grind

/-- A cubic polynomial expansion of the scalar source Cayley transform. -/
theorem scalarCayleyNumerator (x y : Rat) :
  (x-y) - (x-y)*(1+x*y) = -(x-y)*x*y := by grind

/-- If a decreasing crossing is within an error band around a static affine pencil,
its zero lies in the same interval around the static eigenvalue. -/
theorem crossingSlack (l phi e : Rat) (h1 : -e ≤ l-phi) (h2 : l-phi ≤ e) :
  l-e ≤ phi ∧ phi ≤ l+e := by grind

/-- A linear-clock trace sum with N=r² and per-trace error C/r has full normalized
energy error at most a constant times 1/r. Finite denominator-cleared form. -/
theorem linearClockScaling (r C B : Rat) :
  (B*r*r)*(2*r*r)*C = 2*B*C*(r*r*r*r) := by grind

#print axioms cotTaylorNumerator
#print axioms maxDamping
#print axioms minDamping
#print axioms scalarCayleyNumerator
#print axioms crossingSlack
#print axioms linearClockScaling
end Bgs.StaticGaussianFinite
