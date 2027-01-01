import Lean
/-! Bounded algebra for literal signed collision harmonics, affine determinant,
and cancelling-column contractions only. No analytic W6/FUP/pressure proof. -/
namespace Bgs.LiteralCollisionWickFinite

theorem signedPowerDifference (p q : Int) : (p+q)+(p-q)=2*p := by omega
theorem soleBalancedQuadratic (p q : Nat) (h : p+q=2) (hs : p=q) : p=1 ∧ q=1 := by omega

theorem affineDetWithUnitDet (x y z w a b : Rat) (h : x*w-y*z=1) :
  (a+b*x)*(a+b*w)-(b*y)*(b*z)=a*a+a*b*(x+w)+b*b := by grind

theorem collapsedConstraint (a b y : Rat) (h : a+b=0) : a*y+b*y=0 := by grind

theorem twoPairWickSigns (a b c d : Rat) :
  (a-b)-(c-d)=a-b-c+d := by grind

#print axioms signedPowerDifference
#print axioms soleBalancedQuadratic
#print axioms affineDetWithUnitDet
#print axioms collapsedConstraint
#print axioms twoPairWickSigns
end Bgs.LiteralCollisionWickFinite
