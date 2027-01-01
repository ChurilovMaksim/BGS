import Lean
/-! Finite real identities of the balanced two-box Weyl characters, and the degree-four obstruction. No TV/CLT assertion is formalized here. -/
namespace Bgs.NativePairAndOptimalRotationFinite

-- h,g are the two quadratic Schur values; u,v are the real and imaginary parts of h·conj g.
theorem fourCharactersSum (h2 g2 u p : Rat)
 (h: h2+g2+2*u = p^2) :
 (h2-p)+(u-p+1)+(u-p+1)+(g2-p)=p^2-4*p+2 := by grind

theorem imaginaryPairCancels (v : Rat) : v + (-v)=0 := by grind

theorem defectKillsThree :
  let p : Rat := 1
  let h : Rat := (p^2+(-1))/2
  let g : Rat := (p^2-(-1))/2
  h^2-p=-1 ∧ h*g-p+1=0 ∧ g*h-p+1=0 ∧ g^2-p=0 := by dsimp; grind

theorem quarticWitnessBound (p : Rat) (h1 : 7/8 ≤ p) (h2 : p ≤ 9/8) :
 p^2-4*p+2 ≤ -(1/2) := by
 have h0 : 0 ≤ p-7/8 := by grind
 have hu : 0 ≤ 9/8-p := by grind
 have hprod:=Rat.mul_nonneg h0 hu
 grind

theorem fourSmallCannotSum (a b c d : Rat)
 (h1 : -(1/8) < a) (h2 : -(1/8) < b) (h3 : -(1/8) < c) (h4 : -(1/8) < d) :
 -(1/2) < a+b+c+d := by grind

theorem casimirTwoBox (N e f : Int) : (4*N+2*e+2*f) = 2*(2*N+e+f) := by grind

theorem shiftInfoCancellation (a b q : Rat) :
 (1-q)*(a-b)^2=(1-q)*a^2+(1-q)*b^2-2*(1-q)*a*b := by grind

theorem clockCrossEnergy (u v q : Rat) (h : (1-q)*v=q) :
 q*(u-1)+v*((1-q)+q*u)=v*u := by grind

theorem degreeFourRoot (t : Rat) : (t-1)^2-2*(t-1)-1=t^2-4*t+2 := by grind

#print axioms fourCharactersSum
#print axioms imaginaryPairCancels
#print axioms defectKillsThree
#print axioms quarticWitnessBound
#print axioms fourSmallCannotSum
#print axioms casimirTwoBox
#print axioms shiftInfoCancellation
#print axioms clockCrossEnergy
#print axioms degreeFourRoot
end Bgs.NativePairAndOptimalRotationFinite
