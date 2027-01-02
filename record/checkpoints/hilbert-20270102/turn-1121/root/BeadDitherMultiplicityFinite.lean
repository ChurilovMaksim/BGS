import Lean
/-! Exact finite arithmetic of the dither and multiplicity formulas. -/
namespace Bgs.BeadDitherMultiplicityFinite

theorem rawLinear (s w c m : Rat) (h : w=s+m) :
    c*w-c*s=c*m := by grind

theorem complexSquare (a b x y d : Rat) :
    (a+d*x)^2+(b+d*y)^2=a^2+b^2+2*d*(a*x+b*y)+d^2*(x^2+y^2) := by grind

theorem conditionalMean (a s d : Rat) (h : s+d^2=1) :
    s*a+d^2-1=s*(a-1) := by grind

theorem centeredMeanProduct (x y s : Rat) :
    (s*x)*(s*y)=s^2*x*y := by grind

theorem noncentralVariance (a d : Rat) :
    d^4+2*d^2*a = d^2*(d^2+2*a) := by grind

theorem properDisplacement (a b c : Rat) (ha : 0 < a) (hb : 0 < b)
    (h : a+b=c) :
    0<a ∧ a<c := by grind

theorem darkLabelCount (m : Nat) (h : m ≥ 1) : m-1+1=m := by omega

theorem repeatedDark (m j : Nat) (_h : j<m) :
    (m-j)-1=m-(j+1) := by omega

theorem properRank (k n : Nat) (h : k<n) : k+1≤n := by omega

#print axioms rawLinear
#print axioms complexSquare
#print axioms conditionalMean
#print axioms centeredMeanProduct
#print axioms noncentralVariance
#print axioms properDisplacement
#print axioms darkLabelCount
#print axioms repeatedDark
#print axioms properRank
end Bgs.BeadDitherMultiplicityFinite
