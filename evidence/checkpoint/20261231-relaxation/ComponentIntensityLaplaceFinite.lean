import Lean

/-! Rational finite algebra guards only. The finite generator estimate, compact weak
limits, ergodic density and Laplace uniqueness are analytic, not formalized. -/
namespace Bgs.ComponentIntensityLaplaceFinite

theorem chainIntegrand (D E X XH Y Xx g p : Rat) (_hp : p ≠ 0) :
  (-D * E) * (X*XH/2 - Y*Xx/(4*p)) + D*D*E*g/2 =
  -D*E*X*XH/2 + D*E*Y*Xx/(4*p) + D*D*E*g/2 := by grind

theorem integrationCoefficient (p E XH Yx : Rat) (hp : p ≠ 0)
    (hcr : Yx = -2*p*XH) : Yx*E/(4*p) = -E*XH/2 := by grind

theorem doubledAge (C b H : Rat) (_hH : H ≠ 0) :
  C*(b+b)/H = C*b/H+C*b/H := by grind

theorem scaledAge (C b H a : Rat) (hH : H ≠ 0) (ha : a ≠ 0) :
  C*(a*b)/(a*H) = C*b/H := by grind

#print axioms chainIntegrand
#print axioms integrationCoefficient
#print axioms doubledAge
#print axioms scaledAge
end Bgs.ComponentIntensityLaplaceFinite
