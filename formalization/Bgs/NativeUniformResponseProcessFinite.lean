import Lean
/-! Scalar finite polarization, interpolation and averaging factors.
    No moment-transfer or chaining theorem is claimed as mechanized here. -/
namespace Bgs.NativeUniformResponseProcessFinite
theorem pol (a b : Rat) : 2*a*b=a*a+b*b-(a-b)*(a-b) := by grind
theorem tensorInc (a b c d : Rat) : a*b-c*d = (a-c)*b+c*(b-d) := by grind
theorem midpointGap (a b : Rat) : 2*(a*a+b*b)-(a+b)*(a+b)=(a-b)*(a-b) := by grind
theorem interpolateIncrement (s a b : Rat) :
   (1-s)*a+s*b-a=s*(b-a) := by grind
theorem pulseFourthPair (z u : Rat) :
    (z+u)^4+(z-u)^4=2*z^4+12*z^2*u^2+2*u^4 := by grind
theorem fourthOrderCount (n : Int) :
   n+3*n*(n-1)=3*n^2-2*n := by grind
theorem dyadicChoose (q k qα : Int) (h : 2*k+2*qα<q) :
   0<q-2*k-2*qα := by omega
end Bgs.NativeUniformResponseProcessFinite
#print axioms Bgs.NativeUniformResponseProcessFinite.pol
#print axioms Bgs.NativeUniformResponseProcessFinite.pulseFourthPair
#print axioms Bgs.NativeUniformResponseProcessFinite.dyadicChoose
