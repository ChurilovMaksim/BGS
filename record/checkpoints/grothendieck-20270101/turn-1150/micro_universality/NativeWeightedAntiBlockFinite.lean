import Lean
/-! Finite algebra only. The anti-root estimates, actual scalar phase,
    pressure comparability, and asymptotic block contraction are not
    formalized in this file. -/
namespace Bgs.NativeWeightedAntiBlockFinite

theorem fourTermVariance (a b c d : Rat) :
  4*(a^2+b^2+c^2+d^2)-(a+b+c+d)^2 =
  (a-b)^2+(a-c)^2+(a-d)^2+(b-c)^2+(b-d)^2+(c-d)^2 := by grind

theorem weightedSquaredDefect (a b ur ui vr vi : Rat)
    (hu : ur^2+ui^2=1) (hv : vr^2+vi^2=1) :
    a*((ur-vr)^2+(ui-vi)^2)+b*((vr-ur)^2+(vi-ui)^2)
      = 2*(a+b)*(1-(ur*vr+ui*vi)) := by grind

theorem scalarFactorization (base a b : Rat) (h : base≠0) :
    base*(a/base)*(b/base)=a*b/base := by grind

-- Exact Gram obstruction: off-diagonal rho can have large coherent row sum.
theorem finiteCoherentRow (r : Rat) : (1-r)+100*r=1+99*r := by grind

#print axioms fourTermVariance
#print axioms weightedSquaredDefect
#print axioms scalarFactorization
#print axioms finiteCoherentRow
end Bgs.NativeWeightedAntiBlockFinite
