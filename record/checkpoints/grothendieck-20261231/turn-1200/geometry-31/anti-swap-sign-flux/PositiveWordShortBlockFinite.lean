import Lean

/-! Elementary scalar bookkeeping only. No operator Fourier calculus, aperture leakage,
trace-class interpolation or random-unitary convergence formalized here. -/
namespace Bgs.PositiveWordShortBlockFinite

theorem quadraticCrossing (a b c d : Rat) :
  (a+b)*(c+d)-a*c=b*(c+d)+a*d := by grind

theorem projectionExpansion (p r u : Rat) (_hp : p*p=p) :
  p*r*u*r*p-p*r*p*u*p*r*p = p*r*(1-p)*u*r*p+p*r*p*u*(1-p)*r*p := by grind

theorem powerRecurrence (j : Nat) : 2*(j+1)*j+2*j+2 = 2*(j+1)*(j+1) := by grind

theorem chordSquare (x y : Rat) (h : x*x+y*y=1) :
  (x-1)^2+y*y=2*(1-x) := by grind

theorem positiveLawMass (a b c : Rat) (h : a+b+c=1) :
  (a+b+c)^8=1 := by rw [h]; decide

theorem quadraticPowerArithmetic (ell : Nat) : ell*(ell-1)≤ell*ell := Nat.mul_le_mul_left ell (Nat.sub_le ell 1)

#print axioms quadraticCrossing
#print axioms projectionExpansion
#print axioms powerRecurrence
#print axioms chordSquare
#print axioms positiveLawMass
#print axioms quadraticPowerArithmetic
end Bgs.PositiveWordShortBlockFinite
