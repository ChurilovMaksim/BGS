import Lean

/-! Finite algebra of the W6 distributional midpoint identity, traceless
    correction, discrete Green-function curvature and quadratic calibration.
    Analytic/native design and sample-concentration statements are external. -/
namespace Bgs.NativeConvexSusceptibilityFinite

theorem affineSecond (a b j : Rat) :
 (a+b*(j+1))-2*(a+b*j)+(a+b*(j-1))=0 := by grind

theorem scalarSecond (j : Rat) : (j+1)^2-2*j^2+(j-1)^2=2 := by grind

theorem scalarRestore (j p q r x : Rat) (h : p-2*q+r=2*(x-1)) :
 (p+(j+1)^2)-2*(q+j^2)+(r+(j-1)^2)=2*x := by grind

theorem integerHat (j k : Int) :
 (max (j+1-k) 0)-2*(max (j-k) 0)+(max (j-1-k) 0) = if j=k then 1 else 0 := by omega

theorem cuspCoefficients (r : Rat) : 256*r-128=128*(2*r-1) := by grind

theorem quadraticCalibration :
 (2:Rat)*((7/4)^3-(5/4)^3)/3-(3/2)^2=1/48 ∧ (128:Rat)/48=8/3 := by grind

theorem pathwiseWarning : (1:Int)-2*4+1 < 0 := by decide

end Bgs.NativeConvexSusceptibilityFinite
