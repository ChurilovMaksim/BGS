import Lean

/-! Scoped algebraic checks for the corrected screened kernel and the scalar
positive Poisson marked family. The weighted analytic approximation and
native weak-law implications are not formalized here. -/
namespace Bgs.PositivePoissonScreenedWardFinite

theorem centerCorrectionThree (f g h a b c : Rat) (hf : f+g+h=0) :
    f*b+g*a+f*c+h*a+g*c+h*b=-(f*a+g*b+h*c) := by grind

theorem positiveProbeLeading (A B X Y : Rat) :
    Y*(2*A*B)-B*(2*X*Y)=2*B*Y*(A-X) := by grind

theorem sameProbeCR (A B Bt By : Rat) :
    (-Bt)*(2*A*B)-B*(-2*((-By)*B+A*Bt))=-2*B*B*By := by grind

theorem heightCubicDerivative (B By Q3 Q4 c C : Rat) :
    -2*B*B*By+(4*c*C*Q3-4*Q4)=(2/3)*(6*c*C*Q3-6*Q4-3*B*B*By) := by grind

theorem markedSquare (Q2 Q3 Q4 c C : Rat) :
    8*c*C*Q3-4*c*c*Q2-4*Q4=4*c*C*Q3-4*c*c*Q2+(2/3)*(6*c*C*Q3-6*Q4) := by grind

theorem positiveMarkDerivative (B Bt Qt V2 : Rat) :
    (-Bt)*(-Qt/2)-B*V2=Bt*Qt/2-B*V2 := by grind

theorem partialFractionCommonDrift (a b c d X : Rat) (h : a+b+c+d=0) :
    a*X+b*X+c*X+d*X=0 := by grind

end Bgs.PositivePoissonScreenedWardFinite
#print axioms Bgs.PositivePoissonScreenedWardFinite.centerCorrectionThree
#print axioms Bgs.PositivePoissonScreenedWardFinite.positiveProbeLeading
#print axioms Bgs.PositivePoissonScreenedWardFinite.sameProbeCR
#print axioms Bgs.PositivePoissonScreenedWardFinite.heightCubicDerivative
#print axioms Bgs.PositivePoissonScreenedWardFinite.markedSquare
#print axioms Bgs.PositivePoissonScreenedWardFinite.positiveMarkDerivative
#print axioms Bgs.PositivePoissonScreenedWardFinite.partialFractionCommonDrift
