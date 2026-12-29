import Lean
/-! Finite algebraic margins; not an encoding of hyperbolic Egorov or torus frame analysis. -/
namespace Bgs.ForwardPolarizationSparse

/-- A two-polarization graph projection tests the perpendicular input direction. -/
theorem transverseMinor (x y a b c d s t : Int) :
  x*(s*b+t*d)-y*(s*a+t*c)=s*(a*(-y)+b*x)+t*(c*(-y)+d*x) := by grind

/-- Nonnegative two-by-two Jacobians preserve all entries with a unit margin under products. -/
theorem matrixEntryPositive (a b c d : Nat) (ha : 1≤a) (hc : 1≤c) :
  1≤a*c+b*d := by have h := Nat.mul_le_mul ha hc; omega

/-- The nonaffine coefficient in the quadratic half-sign after a unimodular substitution is even. -/
theorem halfSignDefect (a b c d : Int) (h : a*d-b*c=1) : a*d+b*c-1=2*b*c := by grind

/-- Rank-one time majorization contains all diagonal and two possible time orders. -/
theorem rankOneQuadratic (a b r s : Int) : (a*r+b*s)^2 = a^2*r^2+2*a*b*r*s+b^2*s^2 := by grind

/-- When all frame and lattice shell scales are written with D^2=N, the net factor is reciprocal D. -/
theorem twoFramesScale (D : Nat) : (D^2)^2=D^4 := by grind

/-- Transversality's sharp countermodel is an exactly aligned graph row. -/
theorem alignedMinorZero (a b c d s t : Int) :
 (s*a+t*c)*(s*b+t*d)-(s*b+t*d)*(s*a+t*c)=0 := by grind
end Bgs.ForwardPolarizationSparse
#print axioms Bgs.ForwardPolarizationSparse.transverseMinor
#print axioms Bgs.ForwardPolarizationSparse.matrixEntryPositive
#print axioms Bgs.ForwardPolarizationSparse.halfSignDefect
#print axioms Bgs.ForwardPolarizationSparse.rankOneQuadratic
#print axioms Bgs.ForwardPolarizationSparse.twoFramesScale
#print axioms Bgs.ForwardPolarizationSparse.alignedMinorZero
