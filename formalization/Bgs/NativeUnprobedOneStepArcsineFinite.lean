import Lean

/-! True four fixed-point coefficients and finite interference/lacunary algebra;
not a formal proof of odd stationary phase or equidistribution. -/
namespace Bgs.NativeUnprobedOneStepArcsineFinite

theorem trueCurvatureDiff :
 ((-784/5:Rat)+(2/25)*(-3/5))-((-784/5)+(2/25)*(3/5)) = -12/125 := by grind

theorem physicalShearGap (r:Rat) : -(r/2)*(-12/125)=6*r/125 := by grind

theorem returnJacobian (d:Rat) : (1-(3+4*d))*(1-3)-4*(2+3*d)= -4-4*d := by grind

theorem squareInterference (a b c s:Rat) (h:c*c+s*s=1) :
 (a+b*c)*(a+b*c)+(b*s)*(b*s) = a*a+b*b+2*a*b*c := by
 have hb:b*b*(c*c+s*s)=b*b := by simp[h]
 grind

theorem oddHalfPhase (n:Int) : (2*n+1)%2=1 := by omega

theorem towerResidue (n:Nat) : 41^n%4=1 := by
 induction n with
 | zero => decide
 | succ n ih => rw [Nat.pow_succ,Nat.mul_mod,ih]

theorem lagCovarianceFactor (d k:Rat) : (d*d/2)*k=d*d*k/2 := by grind

theorem mergedArcDiameter (b e:Rat) : 2*(b+1)*e+2*e=(2*b+4)*e := by grind

theorem fibreDistanceProduct (u e:Rat) : 8*(u*e)=u*(8*e) := by grind

#print axioms trueCurvatureDiff
#print axioms physicalShearGap
#print axioms returnJacobian
#print axioms squareInterference
#print axioms oddHalfPhase
#print axioms towerResidue
#print axioms lagCovarianceFactor
#print axioms mergedArcDiameter
#print axioms fibreDistanceProduct
end Bgs.NativeUnprobedOneStepArcsineFinite
