import Lean

/-! Bounded real algebra, not Gaussian integration, fractional differentiation,
stationary measures, weak convergence or the asymptotic dominated limit. -/
namespace Bgs.GaugeFreeGaussianPointwiseFinite

theorem harmonicDifference (p q : Rat) (h : p+q ≠ 0) :
    (p+q)-(p-q)^2/(p+q)=4*p*q/(p+q) := by grind

theorem shiftedSquares (p q x z : Rat) :
    p*(x-z)^2+q*(x+z)^2 = (p+q)*x*x+2*z*(q-p)*x+(p+q)*z*z := by grind

theorem completedSquare (s d x z : Rat) (hs : s ≠ 0) :
    s*x*x-2*d*z*x = s*(x-d*z/s)^2-d*d*z*z/s := by grind

theorem shiftDifference (x z : Rat) :
    (x+z)^2-(x-z)^2=4*x*z := by grind

#print axioms harmonicDifference
#print axioms shiftedSquares
#print axioms completedSquare
#print axioms shiftDifference
end Bgs.GaugeFreeGaussianPointwiseFinite
