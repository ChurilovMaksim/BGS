import Std
/-! Scalar/octagonal finite guards only; no semiclassical or probabilistic formalization. -/
namespace Bgs.NativeGaborAbsolute
def sqTraceGr (a b c d : Int) := a*a+b*b+c*c+d*d
def gramDet (a b c d : Int) := (1+a*a+b*b)*(1+c*c+d*d)-(a*c+b*d)^2
theorem gramIdentity (a b c d : Int) :
  gramDet a b c d = 1+sqTraceGr a b c d+(a*d-b*c)^2 := by
    unfold gramDet sqTraceGr
    grind
theorem nativeGram : gramDet 3 (-4) (-2) 3=40 := by decide
theorem nativeTwoDefectIndex : ((1-17)*(1-17)-24*12:Int)= -32 := by decide
theorem nativePositiveOverSignedSqu : (4*40:Nat)=5*32 := by decide
theorem divisorDecayMargin : (29:Nat)^2>6*5^2 := by decide
#print axioms gramIdentity
#print axioms nativeGram
#print axioms nativeTwoDefectIndex
#print axioms nativePositiveOverSignedSqu
#print axioms divisorDecayMargin
end Bgs.NativeGaborAbsolute
