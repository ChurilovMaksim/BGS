import Std
/-!
Arithmetic kernels for the nonnative four-leg ensemble: local plaquette,
sector ranks, centered norms and the normalized high-rank loss.  This file
does not formalize compact Lie or Haar theory and makes no native BGS claim.
-/
namespace Bgs.UniversalEscapeHeisenbergCountermodelFinite

theorem controlledPlaquette (i j k l : Int) :
    i*j+k*l-k*j-i*l=(i-k)*(j-l) := by grind

theorem fixedPointDefectZero (i j : Int) :
    i*j+i*j-i*j-i*j=0 := by omega

theorem rankOneRotationPhase : (24:Int)^2+7^2=25^2 ∧ (25:Int)-24=1 ∧ (1:Int)^2+7^2=2*25 := by decide

theorem signSectorCountPos (a b : Int) :
    a*(a+1)*b*(b+1)+a*(a-1)*b*(b-1)=2*(a*b)*(a*b+1) := by grind

theorem signSectorCountNeg (a b : Int) :
    a*(a+1)*b*(b-1)+a*(a-1)*b*(b+1)=2*(a*b)*(a*b-1) := by grind

theorem centeredNormPos (a b : Int) :
    (a*b+1)^2-(b+a)^2=(a^2-1)*(b^2-1) := by grind

theorem centeredNormNeg (a b : Int) :
    (a*b-1)^2-(b-a)^2=(a^2-1)*(b^2-1) := by grind

theorem localDefectFactor (a b c : Int) :
    c*(a^2-1)*(b^2-1)=c*(a-1)*(b-1)*(a+1)*(b+1) := by grind

theorem rescaledRatePos (a b : Int) :
    a*b+1-a*(b+1)=1-a := by grind

theorem rescaledRateNeg (a b : Int) :
    a*b-1-a*(b+1)= -1-a := by grind

theorem blockRelabelBudget (x y bound eps : Nat)
    (hxy : bound ≤ x+y) (hx : x ≤ eps) (hy : y ≤ eps) : bound ≤ 2*eps := by omega

end Bgs.UniversalEscapeHeisenbergCountermodelFinite
