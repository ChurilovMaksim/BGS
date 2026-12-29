import Lean

/-! Finite kernels for the periodic-character equivalence: integer winding
sheet, affine-group cocycle, parity of the ordinary Weyl determinant,
periodic telescoping and common-shift cancellation. No formalization of
Livšic regularity, Egorov, or a limiting point process is claimed. -/
namespace Bgs.NativePeriodicCharacterEquivalenceFinite

def sig (a b c d : Int) : Int := c*b-a*d

def shift (x y a b : Int) : Int := b*b-2*a*a+(2*a+b)*y-(2*a+2*b)*x

theorem doubledNativeCharacter (x y a b : Int) :
  2*shift x y a b = sig a b (3*a+2*b) (4*a+3*b) + sig x y (4*a+2*b) (4*a+4*b) := by
  simp [shift,sig]; grind

theorem bareComparisonPhase (x y a b : Int) :
  2*shift x y a b = -(sig a b x y + sig (a+x) (b+y) (-(3*a+2*b)) (-(4*a+3*b))) := by
  simp [shift,sig]; grind

theorem windingCocycle (x y a b c d : Int) :
  shift x y a b + shift (x-2*a-2*b) (y-4*a-2*b) c d = shift x y (a+c) (b+d) := by
  simp [shift]; grind

theorem ordinaryDeterminantParity (x y a b : Int) :
  (x-2*a-2*b)*(y-4*a-2*b)-x*y = 2*((-a-b)*y+(-2*a-b)*x+2*(-a-b)*(-2*a-b)) := by grind

theorem reverseScalar (x y a b : Int) :
  shift (x-2*a-2*b) (y-4*a-2*b) (-a) (-b) = -shift x y a b := by
  simp [shift]; grind

def accum (h : Nat→Rat) : Nat→Rat
 | 0 => 0
 | n+1 => accum h n + h n

theorem periodicOriginal (h : Nat→Rat) (n : Nat) :
  accum (fun i=> h i-h (i+1)) n = h 0-h n := by
  induction n with
  | zero => simp [accum]; grind
  | succ n ih => simp only [accum,ih]; grind

theorem trivialPeriodicCharacter (h : Nat→Rat) (n : Nat) (hc : h n=h 0) :
  accum (fun i=> h i-h (i+1)) n = 0 := by rw [periodicOriginal,hc]; grind

theorem lagShiftCancels (x y a b j : Rat) :
  ((y+b)-(x+a))-(y-x) = (b-j)-(a-j) := by grind

#print axioms doubledNativeCharacter
#print axioms bareComparisonPhase
#print axioms windingCocycle
#print axioms ordinaryDeterminantParity
#print axioms reverseScalar
#print axioms periodicOriginal
#print axioms trivialPeriodicCharacter
#print axioms lagShiftCancels
end Bgs.NativePeriodicCharacterEquivalenceFinite
