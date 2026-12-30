import Lean
/-! Finite algebra for one-side angular sectors and static source contour residues.
Complex analytic contour manipulations, determinant kernels, root integrals and
native short-prefix comparison are not formalized. -/
namespace Bgs.SignedSourceContourFinite

/-- Squared-modulus comparison of Möbius numerator/denominator on a horizontal line. -/
theorem mobiusModulusSign (x y h : Rat) :
  (h*x)*(h*x)+(2+h*y)*(2+h*y)-((h*x)*(h*x)+(2-h*y)*(2-h*y))=8*h*y := by grind

/-- Rational numerator of residue decomposition at one source and the diagonal pole. -/
theorem singleResidue (z w a : Rat) : z-a=(z-w)+(w-a) := by grind

/-- Polynomial numerator for the twice-confluent source residue identity. -/
theorem doubleResidue (z w a : Rat) :
  (z-a)*(z-a)=(z-w)*(w-a)+(z-w)*(z-a)+(w-a)*(w-a) := by grind

/-- k=2 signed determinant cross decomposition, with each pure side counted once. -/
theorem pairMixedDet (r11 r12 r21 r22 l11 l12 l21 l22 u11 u12 u21 u22 : Rat) :
  ((r11+l11-u11)*(r22+l22-u22)-(r12+l12-u12)*(r21+l21-u21)) -
  ((r11+l11)*(r22+l22)-(r12+l12)*(r21+l21)) -
  ((r11-u11)*(r22-u22)-(r12-u12)*(r21-u21)) + (r11*r22-r12*r21) =
  -l11*u22-u11*l22+l12*u21+u12*l21 := by grind

/-- Difference of squared Gaussian arguments in the universal diagonal residue. -/
theorem residueExponent (z x y : Rat) : (z-x)*(z-x)-(z-y)*(z-y)=2*z*(y-x)+x*x-y*y := by grind

#print axioms mobiusModulusSign
#print axioms singleResidue
#print axioms doubleResidue
#print axioms pairMixedDet
#print axioms residueExponent
end Bgs.SignedSourceContourFinite
