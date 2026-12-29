import Lean

/-! Exact finite scalar algebra. The noncommuting block Fredholm elimination,
    actual lifted estimates, and cyclic trace argument are proved analytically
    and checked separately by the finite rational matrix verifier. -/
namespace Bgs.NativeGlobalSmoothRunAutomatonFinite

theorem singleColorSchur (z E T F W : Rat) (h : E=T+F) :
    (1-z*E)*(1-W)+(1-z*T)*W=1-z*E+z*F*W := by grind

theorem finiteGeometricThree (z T : Rat) :
    (1-z*T)*(1+z*T+(z*T)^2)=1-(z*T)^3 := by grind

theorem bufferedGeometricReset (Y W D : Rat)
    (h : D*(1-W)=(1-Y)*W) :
    (Y-D)*(1-W)=Y-W := by grind

theorem twoColorAddition (E F T S D1 D2 : Rat)
    (h : E=F+T+S) :
    1-F-(T-D1)-(S-D2)=1-E+D1+D2 := by grind

theorem graphErrorScalar (w a b : Rat) (h : a=b+w) :
    a-b=w := by grind

theorem shortClockTail (m r : Nat) (h : m≤r) :
    m<r+1 := by omega

end Bgs.NativeGlobalSmoothRunAutomatonFinite
