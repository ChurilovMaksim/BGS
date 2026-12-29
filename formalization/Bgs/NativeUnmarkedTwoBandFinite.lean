import Lean

/-! Finite algebraic kernels for the native two-reading obstruction and conditional regular-value theorem. No native asymptotic or arithmetic Julia/Lean black box is asserted. -/
namespace Bgs.NativeUnmarkedTwoBandFinite

theorem sortedDifference (top second bottom penultimate : Int)
   (h : second < top) (h' : bottom < penultimate) :
  second - penultimate < top - penultimate ∧ second - penultimate < second - bottom := by omega

theorem genericAssignment (h k a b : Rat) :
  h*a+k*b-(h*b+k*a)=(h-k)*(a-b) := by grind

theorem projectedDifference (x a b : Rat) : x*b-a*x=x*(b-a) := by grind

theorem projectedReversal (x a b : Rat) : a*x-x*b=x*(a-b) := by grind

theorem modulusTag (n : Nat) : (41*n+2)%41=2 ∧ (41*n+3)%41=3 := by omega

theorem completeIntensityDerivative (p q dp dq : Rat) :
  (dp*q-p*dq)+(p*dq)=dp*q := by grind

theorem homogeneousDoubleWedge (p q a b c d : Rat) :
  (p*a+q*c)*d-(p*b+q*d)*c=p*(a*d-b*c) := by grind

theorem unmarkedBandSeparation (n m : Nat) (h : m<n) : ¬(5*n<4*m) := by omega

theorem projectedMinorNonzero (x y z : Rat) (hx : x ≠ 0) (hyz : y ≠ z) :
  x*z - y*x ≠ 0 := by
  have hdiff : z-y ≠ 0 := by grind
  have hprod : x*(z-y) ≠ 0 := by
    intro h
    rcases (Rat.mul_eq_zero.mp h) with ha | hb
    · exact hx ha
    · exact hdiff hb
  have heq : x*z-y*x = x*(z-y) := by grind
  rw [heq]
  exact hprod

theorem microscopicBoxVolume (a b : Rat) : (2*a)*(2*b)=4*a*b := by grind

theorem threeFallingDeterminant (a b c : Rat) :
  b*(c*(c-1))-c*(b*(b-1)) - (a*(c*(c-1))-c*(a*(a-1))) +
  (a*(b*(b-1))-b*(a*(a-1)))=(b-a)*(c-a)*(c-b) := by grind

theorem trueCurvatureMinor (d₁ d₂ v₁ v₂ : Rat) :
  d₁*v₂-d₂*v₁ = -(v₁*d₂-v₂*d₁) := by grind

end Bgs.NativeUnmarkedTwoBandFinite
