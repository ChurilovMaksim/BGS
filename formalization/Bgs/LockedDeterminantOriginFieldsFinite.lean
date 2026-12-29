import Std
/-! Exact finite statements for normalized determinant phases, raw projective-ray tests,
    and the frequency indexing of the retained Weyl minors. Not a formal proof of mixing. -/
namespace Bgs.LockedDeterminantOriginFieldsFinite

theorem literalSymplectic (a b c d : Int) :
    (-2*a+3*b)*(3*c-4*d)-(3*a-4*b)*(-2*c+3*d)=b*c-a*d := by grind

theorem quadraticPolarDifference (a b c d : Int) :
    (a+c)*(b+d)-a*b-c*d=a*d+c*b := by grind

theorem translatedDeterminantShift (a b n : Int) :
    a*(n-1)+b*(n-1-a)+a*b=(a+b)*(n-1) := by grind

theorem oddShiftScalarEven (a b q : Int) :
    a*((2*q+1)-1)+b*((2*q+1)-1-a)+a*b=2*(a+b)*q := by grind

theorem relativeCentralPhase (u v t : Int) : (u+t)-(v+t)=u-v := by omega

theorem centeredTraceWeightCancels (a b c d : Int) :
    (a-b)+(c-d)-(a+c)+(b+d)=0 := by omega

theorem rawCharacterPeakSlack (D x y : Int) :
    4*D^2-(D+x)^2-y^2-2*D*(D-x)=D^2-x^2-y^2 := by grind

theorem rankOneRayEnergySlack (D x : Int) :
    2*D*(D-x)-(D^2-x^2)=(D-x)^2 := by grind

theorem survivingShiftBand (n a b : Nat) (ha : a≤n) (hb : b≤n)
    (h : n-a≤n-b) : b≤a := by omega

theorem oneRowEndpointMode (n : Int) : (n-1)-0+1=n := by omega

theorem unbalancedGeneratingExponent (a b c : Int) :
    (a+c)-(b+c)=a-b := by omega

theorem twoLevelMatchDetError (a b u v n m : Int) :
    n*(a+u)-m*(b+v)-(n*a-m*b)=n*u-m*v := by grind

theorem mixedTraceTelescoping (a b c d : Int) :
    a*b-c*d=(a-c)*b+c*(b-d) := by grind

theorem noWrongPower (n m p q : Nat) (h : p≠n ∨ q≠m) :
    ¬(p=n ∧ q=m) := by omega

theorem angleMinorVanishingOrder (a : Int) :
    a*(a-1)+a=a^2 := by grind

theorem cubicSmallPower (n : Int) : n*(n^2-1)=n^3-n := by grind

end Bgs.LockedDeterminantOriginFieldsFinite
