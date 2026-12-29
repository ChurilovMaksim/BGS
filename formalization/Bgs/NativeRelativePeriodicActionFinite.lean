import Lean

/-! Finite odd decoding, fixed Gauss return actions and common-sign Hessian
identities. The analytic extraction of odd spectra is not formalized. -/
namespace Bgs.NativeRelativePeriodicActionFinite

def action32 (x r n : Int) : Int := -(3*x*x-2*x*(x+2*r)+3*(x+2*r)*(x+2*r))-16*n*x

theorem halfGridBareActions : action32 0 0 0 % 32=0 ∧ action32 0 2 (-1) % 32=16 ∧
  action32 1 1 (-1) % 32=24 ∧ action32 1 3 (-2) % 32=24 := by decide

theorem fullOddDecoder (x n:Rat) : (2*n+1)*x-2*(n*x)=x := by grind

theorem adjacentOddAlias (x n:Rat) : (n+2)*(x+1/2)-n*(x+1/2)-((n+2)*x-n*x)=1 := by grind

theorem fourfoldNativeCalibration (t:Rat) : 36*t-(3-44*t)+4=1+80*t := by grind

theorem HessianSignSplit (a d s t:Rat) :
  a*s^2-2*s*t+d*t^2 = (a-2)*s^2+(d-2)*t^2+(s^2+t^2)+(s-t)^2 := by grind

theorem commonSign (x y z u:Rat) (hx:x≥0) (hy:y≥0) (hz:z>0) (hu:u≥0) : x+y+z+u>0 := by grind

theorem doubledPhaseCannotDistinguish (x:Rat) : 2*(x+1/2)-2*x=1 := by grind

#print axioms halfGridBareActions
#print axioms fullOddDecoder
#print axioms adjacentOddAlias
#print axioms fourfoldNativeCalibration
#print axioms HessianSignSplit
#print axioms commonSign
#print axioms doubledPhaseCannotDistinguish
end Bgs.NativeRelativePeriodicActionFinite
