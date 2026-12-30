import Lean

/-! Scoped algebraic kernels for the weighted Poisson Ward bilinears and
screened relative score; no spectral velocity rate or asymptotic is formalized. -/
namespace Bgs.NativeWeightedPoissonWardBilinearFinite

theorem weightedLoopTwo (Caa Cab Cbb aa ab ba bb : Rat) :
 Caa*(2*aa*ba)+Cbb*(2*ab*bb)+2*Cab*(aa*bb+ab*ba)=
 2*(aa*Caa*ba+aa*Cab*bb+ab*Cab*ba+ab*Cbb*bb) := by grind

theorem scorePair (u v x y a b : Rat) :
 (u*y-v*x)*a+(x*v-y*u)*b=(u*y-v*x)*(a-b) := by grind

theorem gramHaarZeroSum (f g h a b c : Rat) (hf : f+g+h=0) :
 (f+g+h)*(a+b+c)+(f*a+g*b+h*c)=f*a+g*b+h*c := by grind

theorem tailReference (G sv su aw az ar u v : Rat) :
 G*(sv*aw*u-su*az*v)=G*(sv*(aw-ar)*u-su*(az-ar)*v+ar*(sv*u-su*v)) := by grind

theorem markedDerivativeTwo (G dG sv su u v du dv A B : Rat) :
 dG*(sv*u-su*v)+G*(A*u-B*v+sv*du-su*dv)=
 G*(sv*du-su*dv+u*A-v*B)+dG*(sv*u-su*v) := by grind

theorem bilinearErrorLinear (N x y q r : Rat) :
 (N+1)*(x+y)-(q+r)=((N+1)*x-q)+((N+1)*y-r) := by grind

end Bgs.NativeWeightedPoissonWardBilinearFinite
#print axioms Bgs.NativeWeightedPoissonWardBilinearFinite.weightedLoopTwo
#print axioms Bgs.NativeWeightedPoissonWardBilinearFinite.scorePair
#print axioms Bgs.NativeWeightedPoissonWardBilinearFinite.gramHaarZeroSum
#print axioms Bgs.NativeWeightedPoissonWardBilinearFinite.tailReference
#print axioms Bgs.NativeWeightedPoissonWardBilinearFinite.markedDerivativeTwo
#print axioms Bgs.NativeWeightedPoissonWardBilinearFinite.bilinearErrorLinear
