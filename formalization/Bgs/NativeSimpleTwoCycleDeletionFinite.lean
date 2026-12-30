import Lean
/-! Finite algebra only; finite-rank approximation and native signed estimate analytic. -/
namespace Bgs.NativeSimpleTwoCycleDeletionFinite

theorem twoCycleActivity (a c t z b : Rat) (h : a*t=c) :
  a*a*z*z*b*(1-t*t)=(a*a-c*c)*z*z*b := by grind

theorem jacobiQuotientCleared (f fa gA gC dA dC hA hC : Rat)
    (ha : dA*gA=hA) (hc : dC*gC=hC) (hf : f*dA=dC) (hfa : fa*hA=hC) :
    fa*dA*gA=f*dA*gC := by grind

theorem twoPairFactor (a b c d : Rat) :
  (a+b)*(c+d)=a*c+a*d+b*c+b*d := by grind

theorem offdiagTupleWeight (n d s h : Rat) (hs : s=n*(n-1)*h) :
  d*(d-1)*s=n*(n-1)*(d*(d-1)*h) := by grind

#print axioms twoCycleActivity
#print axioms jacobiQuotientCleared
#print axioms twoPairFactor
#print axioms offdiagTupleWeight
end Bgs.NativeSimpleTwoCycleDeletionFinite
