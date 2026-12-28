import Std
/-! Finite algebraic kernels for exact quantum-torus echo and calibration.
    The weighted Sobolev propagation and native support theorem are analytic. -/
namespace Bgs.PolynomialSpacingIteratedEchoFinite

theorem cocycle (a b c d e f : Int) :
  a*d-b*c+(a+c)*f-(b+d)*e = c*f-d*e+a*(d+f)-b*(c+e) := by grind

theorem starAdjoint (a b c d : Int) : a*d-b*c = -((-c)*(-b)-(-d)*(-a)) := by grind

theorem scalarRemoval (s t u : Int) : s+(t+u)-s-(t+u)=0 := by omega

theorem calibratedPhase (P m : Rat) (h3 : P≤1)
    (hm : 1≤P*m) (hm2 : P*m<1+P) : 1≤P*m ∧ P*m≤2 := by grind

theorem productGain (a b c d : Rat) : (a*b)*c*d=a*(b*c)*d := by grind

theorem stripeFactor (a : Int) (h : a≠0) : (-7)*a≠0 := by omega

end Bgs.PolynomialSpacingIteratedEchoFinite
#print axioms Bgs.PolynomialSpacingIteratedEchoFinite.cocycle
#print axioms Bgs.PolynomialSpacingIteratedEchoFinite.starAdjoint
#print axioms Bgs.PolynomialSpacingIteratedEchoFinite.scalarRemoval
#print axioms Bgs.PolynomialSpacingIteratedEchoFinite.calibratedPhase
#print axioms Bgs.PolynomialSpacingIteratedEchoFinite.productGain
#print axioms Bgs.PolynomialSpacingIteratedEchoFinite.stripeFactor
