import Std
/-! Exact finite variance, gauge, horizon, stopping and threshold arithmetic.
The actual Floquet analysis, invariance principle and full analytic bound are not formalized. -/
namespace Bgs.NativeStableEffectiveCurvatureFinite

theorem scalarJensenTwo (a b : Int) :
    (a-b)^2=2*(a^2+b^2)-(a+b)^2 := by grind

theorem gainLossTwin (ea eb ec h₁ h₂ : Int)
    (hleft : h₁=ea-eb) (hright : h₂=eb-ec) : h₁+h₂=ea-ec := by omega

theorem cauchyAtTwoDates (a b : Int) : (a+b)^2≤2*(a^2+b^2) := by
  have t : 0 ≤ (a-b)^2 := Int.sq_nonneg _
  have s : 2*(a^2+b^2)-(a+b)^2=(a-b)^2 := by grind
  omega

theorem finiteScalarVarianceSplit (n v s : Int) :
    n*s+n*(n-1)*v^2=n^2*v^2+n*(s-v^2) := by grind

theorem blockQuadraticCross (u v : Int) :
    (u+v)^2≤2*(u^2+v^2) := cauchyAtTwoDates u v

theorem scalarCorrectionSign (a b c d : Int) :
    (a+b-c)-(d+b-c)=a-d := by omega

theorem sameSpaceContractionPadding (r s t : Nat) (hs : s≤r) (ht : t≤s) :
    t≤r := by omega

theorem localStableTwoEnds (a b c o : Int)
    (h₁ : a=b+c) (h₂ : o=b) : a-o=c := by omega

theorem directionalCasimirTrace (n : Int) :
    n*(n^2-n)+(n^2-n)*n^2=n^2*(n^2-1) := by grind

/-- On centered traceless inputs the scalar-line correction drops exactly. -/
theorem tracelessCasimirKernel (n x tr : Int) (h : tr=0) :
    n^2*x-n*tr=n^2*x := by rw [h]; simp

theorem greenKuboCauchyTwo (a b c d : Int) :
    (a^2+b^2)*(c^2+d^2)-(a*c+b*d)^2=(a*d-b*c)^2 := by grind

theorem triangularWindowMultiplicity (m lag : Nat) (hlag : lag≤m) :
    (m-lag)+lag=m := by omega

theorem inversePolylogThreshold (R L : Nat) :
    (R^2*L^3)*L^5=R^2*L^8 := by grind

theorem sharpRadialThresholdScale (n V cap : Nat) (h : cap≤n*V) :
    n^2*V^2+n*cap*V≤2*(n*V)^2 := by
  have a : n*V*cap ≤ n*V*(n*V) := Nat.mul_le_mul_left _ h
  have h₁ : n^2*V^2 = (n*V)^2 := by grind
  have h₂ : n*cap*V = n*V*cap := by grind
  have h₃ : n*V*(n*V) = (n*V)^2 := by grind
  omega

end Bgs.NativeStableEffectiveCurvatureFinite

