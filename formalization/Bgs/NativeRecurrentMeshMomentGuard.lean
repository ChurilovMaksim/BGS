import Std
namespace Bgs.NativeRecurrentMesh
theorem determinantScale (a b c d x y u v : Int) :
    (a*x+b*y)*(c*u+d*v)-(c*x+d*y)*(a*u+b*v)
        = (a*d-b*c)*(x*v-y*u) := by grind
theorem nativeQuadratic (x y : Int) :
    x*(2*x+3*y)-y*(3*x+4*y)=2*x*x-4*y*y := by grind
theorem exactOriginMargin : 32 + 16 ≤ 64 := by decide
#print axioms determinantScale
#print axioms nativeQuadratic
#print axioms exactOriginMargin
end Bgs.NativeRecurrentMesh
