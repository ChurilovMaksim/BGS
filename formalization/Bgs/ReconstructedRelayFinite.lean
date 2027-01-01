import Lean

/-! Fresh replacement arithmetic kernels for the reconstructed Hilbert relay.
These verify exact finite algebraic fragments only, not the analytic character
formula, heat convergence, native holonomy decay, or compact-Lie rounding.
No claim to identify unavailable prior Lean files bytewise. -/
namespace Bgs.ReconstructedRelayFinite

-- TRACE2658 rational character/Casimir two-region bookkeeping.
theorem edgeDifference (j N : Rat) (h : 0 ≤ j) (hR : 2*j ≤ N) :
  j*N/2 ≤ j*(N-j) := by
  have ha : 0 ≤ N/2-j := by grind
  have hb : 0 ≤ j*(N/2-j) := Rat.mul_nonneg h ha
  have hc : j*(N/2-j) = j*(N-j)-j*N/2 := by grind
  grind

theorem singleEdgeCorrection (D j k N : Rat) :
  D*N-j*j*k = D*N-(j*k)*j := by grind

theorem chargeVariance (m b V : Rat) :
  m*m+2*m*b+b*b+V = (m+b)^2+V := by grind

theorem twoBlockMixedSign (a b c d : Rat) :
  a*d-b*c = -(b*c-a*d) := by grind

-- TRACE2660/2665 Gaussian shift variance and first-mode drift controls.
theorem ouVarianceComposition (q r : Rat) :
  (1-r*r)+r*r*(1-q*q) = 1-(q*r)^2 := by grind

theorem normalizedRadialSquared (a b : Rat) :
  a*a+b*b = ((a+b)^2+(a-b)^2)/2 := by grind

theorem gaussianCommonAngleEnergy (a b c d : Rat) :
  (a*c-b*d)^2+(a*d+b*c)^2=(a*a+b*b)*(c*c+d*d) := by grind

-- TRACE2667--2669 conditional mean loss and killed-prefix cost arithmetic.
theorem sparseRecursion (a S s : Rat) :
  S-a*(S-s)-s=(1-a)*(S-s) := by grind

theorem sparseDeficit (S s R a : Rat) (hs : 0 ≤ s)
  (hS : R ≤ S) (ha : 0 ≤ a) :
  a*(S-s)*R ≥ a*(R-s)*S := by
  have hd : 0 ≤ S-R := by grind
  have hh : 0 ≤ a*s*(S-R) := Rat.mul_nonneg (Rat.mul_nonneg ha hs) hd
  have he : a*s*(S-R) = a*(S-s)*R-a*(R-s)*S := by grind
  grind

theorem sparseExpectedMark (a theta S s : Rat) :
  (1-theta)*S+theta*(S-a*(S-s)) = s+(1-a*theta)*(S-s) := by grind

theorem centeredGaugeLoss (q a b : Rat) :
  (1-q)*a+q*b-a=q*(b-a) := by grind

-- TRACE2670--2672 tangent cross sum, covariance soft-cut and repair.
theorem realCrossAssembly (a b c d : Rat) :
  (a+b-c-d)^2 = a*a+b*b+c*c+d*d+2*a*b-2*a*c-2*a*d-2*b*c-2*b*d+2*c*d := by grind

theorem positivePartSoftMass (x a : Rat) (h : 0 ≤ a) (hx : a ≤ x) :
  0 ≤ x*x-(x-a)^2 ∧ x*x-(x-a)^2 ≤ 2*a*x := by
  have h1 : 0 ≤ 2*x-a := by grind
  have h2 : 0 ≤ a*(2*x-a) := Rat.mul_nonneg h h1
  have h3 : 0 ≤ a*a := Rat.mul_nonneg h h
  have h4 : x*x-(x-a)^2 = a*(2*x-a) := by grind
  have h5 : 2*a*x-(x*x-(x-a)^2) = a*a := by grind
  constructor <;> grind

theorem coareaSquaredDifference (s t : Rat) :
  s*s-t*t=(s-t)*(s+t) := by grind

theorem squareRepairMass (S B : Rat) (h : B=1-S) :
  S+B=1 := by grind

theorem tensorBottChargeBalance (x n : Int) :
  n*x = x+(n-1)*x := by grind

-- TRACE2675 fixed exponent margins (analytic estimates remain separate).
theorem singleWindingMargin (d : Rat) (hd : 1 ≤ d) :
    (3/4:Rat)*(8*(d+10)) > 4*(d+8) ∧
    (8*(d+10))/2 > 3*(d+8) ∧
    (3/2)*(d+8)-1 > d ∧
    (3/2)*(d+8)-5/2 > d := by grind

theorem elementaryLambdaMargin : (6:Nat)^3 < 4^4 := by decide

#print axioms edgeDifference
#print axioms singleEdgeCorrection
#print axioms chargeVariance
#print axioms twoBlockMixedSign
#print axioms ouVarianceComposition
#print axioms normalizedRadialSquared
#print axioms gaussianCommonAngleEnergy
#print axioms sparseRecursion
#print axioms sparseDeficit
#print axioms sparseExpectedMark
#print axioms centeredGaugeLoss
#print axioms realCrossAssembly
#print axioms positivePartSoftMass
#print axioms coareaSquaredDifference
#print axioms squareRepairMass
#print axioms tensorBottChargeBalance
#print axioms singleWindingMargin
#print axioms elementaryLambdaMargin
end Bgs.ReconstructedRelayFinite
