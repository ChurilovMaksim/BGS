import Std
/-! Finite algebraic kernels for the Casimir clipping and repeated Gaussian Ward bounds.
The analytic operator identities, base/coarea selection and probability estimates are written separately. -/
namespace HorizontalCasimirGaussianFinite

/-- The Casimir mass away from the interval [0,4], expressed in its square-root coordinate. -/
theorem rootTailIdentity (x : Rat) :
  4*(x-1)*(x-1)-x*x=(x-2)*(3*x-2) := by grind

/-- A rank-one covariance difference factors into two coupled vector changes. -/
theorem covarianceDifference (a b c d : Rat) :
  a*b-c*d=(a-c)*b+c*(b-d) := by grind

/-- The scalar variance cost of subtracting a trace value. -/
theorem centeredSquareIdentity (x y : Rat) :
  2*x*x+2*y*y-(x-y)*(x-y)=(x+y)*(x+y) := by grind

/-- The Hellinger flatness gap retains the full squared exponent. -/
theorem hellingerGapFactor (a : Rat) :
  2*(1-a*a)-2*(1-a)=2*a*(1-a) := by grind

/-- Exact fourth moment: two weighted independent real Gaussian coordinates. -/
theorem gaussianFourthMomentTwo (a b : Rat) :
  3*(a+b)*(a+b)-(3*a*a+2*a*b+3*b*b)=4*a*b := by grind

/-- The analogous identity for three independent Gaussian coordinates. -/
theorem gaussianFourthMomentThree (a b c : Rat) :
  3*(a+b+c)*(a+b+c)-(3*a*a+3*b*b+3*c*c+2*a*b+2*a*c+2*b*c)=
  4*(a*b+a*c+b*c) := by grind

/-- Counting ordered choices: each bilinear branch acquires the sum of the two leaf counts. -/
theorem orderedBranches (l r : Nat) : 2*l+2*r=2*(l+r) := by omega

end HorizontalCasimirGaussianFinite
