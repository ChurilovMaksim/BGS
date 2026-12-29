import Lean
/-! Exact finite identities used in the Laurent coefficient and positive Stieltjes inversion. -/
namespace Bgs.RationalLaurentMultiplicity
theorem separatedComplexProduct (x y u v c : Rat) :
    x*(c*x+u)+y*(c*y+v)=c*(x^2+y^2)+(x*u+y*v) := by grind
theorem circularCrossVariance (x y a b : Rat) :
    (x*a+y*b)^2+(y*a-x*b)^2=(x^2+y^2)*(a^2+b^2) := by grind
theorem imaginaryAxisOrder (A B r L : Rat) :
    (1+L*A+r*B)-(1+L*A)=r*B := by grind
theorem conditionalStieltjesStep (q b : Rat) (k : Nat) :
    q*b^k-q*b^(k+1)=q*b^k*(1-b) := by rw [Rat.pow_succ]; grind
theorem sameMarginalsNotSameJoint (n : Int) :
    1+n*n - (n+n) = (n-1)^2 := by grind
end Bgs.RationalLaurentMultiplicity
#print axioms Bgs.RationalLaurentMultiplicity.separatedComplexProduct
#print axioms Bgs.RationalLaurentMultiplicity.circularCrossVariance
#print axioms Bgs.RationalLaurentMultiplicity.imaginaryAxisOrder
#print axioms Bgs.RationalLaurentMultiplicity.conditionalStieltjesStep
#print axioms Bgs.RationalLaurentMultiplicity.sameMarginalsNotSameJoint
