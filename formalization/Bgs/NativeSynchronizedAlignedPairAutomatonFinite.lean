import Lean

/-! Exact finite categorical and two-factor algebra. The doubled Fredholm,
collective column estimates, and semiclassical corrections are analytic. -/
namespace Bgs.NativeSynchronizedAlignedPairAutomatonFinite

theorem matchMismatch (a b c d : Rat) (h1 : a+b=1) (h2 : c+d=1) :
    a*c+b*d+a*d+b*c=1 := by grind

theorem pairCorrection (b g c h R : Rat) :
    b*c*R-g*h*R=(b-g)*c*R+g*(c-h)*R := by grind

theorem twoColorTensor (a b c d : Rat) :
    (a+b)*(c+d)=a*c+b*d+(a*d+b*c) := by grind

theorem determinantOneColor (z D M F W : Rat) (h : D=M+F) :
    (1-z*D)*(1-W)+(1-z*M)*W=1-z*D+z*F*W := by grind

theorem shortClockAllMatch (m r : Nat) (h : m<r) :
    m+1≤r := by omega

end Bgs.NativeSynchronizedAlignedPairAutomatonFinite
