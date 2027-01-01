import Lean
/-! Bounded rational 2x2 matrix and scalar determinant-derivative algebra.
No formalization of the analytic fields, limiting process or spectral claim. -/
namespace Bgs.UnmarkedFiniteApertureDeterminantFinite

def det2 (a b c d : Rat) : Rat := a*d-b*c

theorem sylvester2 (a b c d e f g h : Rat) :
  det2 (1-(a*e+b*g)) (-(a*f+b*h)) (-(c*e+d*g)) (1-(c*f+d*h)) =
  det2 (1-(e*a+f*c)) (-(e*b+f*d)) (-(g*a+h*c)) (1-(g*b+h*d)) := by
  unfold det2
  grind

theorem apertureFactorEntry (g11 g12 b11 b21 : Rat) :
  1-((g11-1)*(b11-1)+g12*b21)=(g11-(g11-1)*b11)-g12*b21 := by grind

theorem apertureOffDiagonalEntry (g11 g12 b12 b22 : Rat) :
  -((g11-1)*b12+g12*(b22-1))=g12-((g11-1)*b12+g12*b22) := by grind

theorem logDerivativeDifference (dv v du u : Rat) (hv : v ≠ 0) (hu : u ≠ 0) :
  ((dv*u-v*du)/(u*u))/(v/u)=dv/v-du/u := by grind

theorem poissonConstantsCancel (p q pi : Rat) (hp : pi ≠ 0) :
  -((pi-pi*p)-(pi-pi*q))/pi=p-q := by grind

#print axioms sylvester2
#print axioms apertureFactorEntry
#print axioms apertureOffDiagonalEntry
#print axioms logDerivativeDifference
#print axioms poissonConstantsCancel
end Bgs.UnmarkedFiniteApertureDeterminantFinite
