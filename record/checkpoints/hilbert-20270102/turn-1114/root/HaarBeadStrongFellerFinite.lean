import Lean
/-! Exact bounded algebra for the strong-Feller rank-one proof.
The analytic change-of-variables and weak-limit probability argument
remain in the companion mathematical source. -/
namespace Bgs.HaarBeadStrongFellerFinite

theorem normalizedLevel (s e c b : Rat) (h : s+e ≠ 0)
    (h1 : b/(s+e)=c) : b-c*s-c*e=0 := by grind

theorem cauchyTwoNumerator (x1 x2 y1 y2 : Rat) :
    (y1-x2)*(y2-x1)-(y1-x1)*(y2-x2) =
    (x2-x1)*(y1-y2) := by grind

theorem distinctProduct (x y : Rat) (hx : x ≠ 0) (hy : y ≠ 0) :
    x*y ≠ 0 := by grind

theorem linearRootDifference (a b u v : Rat)
    (h : a*u+b*v=0) (h2 : a*u-b*v=0) (ha : a ≠ 0) (hb : b ≠ 0) :
    u=0 ∧ v=0 := by grind

theorem conditionalRowScale (a b c d r s : Rat) :
    (r*a)*(s*d)-(r*b)*(s*c)=r*s*(a*d-b*c) := by grind

theorem residueTransfer (a b c d : Rat) :
    (a-b)*(a-c)-(a-b)*(a-d)=(a-b)*(d-c) := by grind

theorem commonShiftDifference (a b r : Rat) : (a+r)-(b+r)=a-b := by grind

theorem constantSumPairDirection (a b c h : Rat) :
    (a+h)+(b-h)+c=a+b+c ∧ (a+h)-(b-h)=(a-b)+2*h := by grind

theorem twoWindowCount (n : Nat) : (n+1)+1=n+2 := by omega

#print axioms normalizedLevel
#print axioms cauchyTwoNumerator
#print axioms distinctProduct
#print axioms linearRootDifference
#print axioms conditionalRowScale
#print axioms residueTransfer
#print axioms commonShiftDifference
#print axioms constantSumPairDirection
#print axioms twoWindowCount
end Bgs.HaarBeadStrongFellerFinite
