import Lean

/-! Exact finite gates for the all-level closed observation argument. These do not
formalize Galois correspondence, analytic prefactors, or Lindemann--Weierstrass. -/
namespace Bgs.ClosedObservatoryJetFinite

theorem primitiveFirstEntry : Nat.gcd 3 41=1 := by decide
theorem realQuadraticCharacter : (9:Nat)^2%41=40 := by decide
theorem quadraticSumNorm : (40:Int)-(-1)=41 := by decide
theorem midpointQNumerator : (14:Int)*125-16*125/10-3*16*125/500=1538 := by decide
theorem midpointBrNumerator : (1538:Int)*2=3076 := by decide
theorem midpointBrDenominator : (125:Nat)^2=15625 := by decide
theorem coefficientInvolution (c d x y : Int) :
    (c+d)*(x+y)-(c-d)*(x-y)=2*(c*y+d*x) := by grind
theorem rationalCommutatorElimination (c d i : Int) (h:c+i*d=0) :
    -(c)=i*d := by omega
theorem lowerZeroTerms (a b c d : Int) (ha:a=0) (hb:b=0) :
    a*d+b*c=0 := by grind
theorem collectiveThirdJet (f₀ f₁ f₂ f₃ b₀ b₁ b₂ b₃ : Int)
    (h₀:f₀=0) (h₁:f₁=0) (h₂:f₂=0) :
    f₀*b₃+f₁*b₂+f₂*b₁+f₃*b₀=f₃*b₀ := by grind
theorem hiddenAffineTranslation (b c j a : Int) : a+j*(c-b)=a+j*c-j*b := by grind
theorem commonConductorBound (j l D : Nat) (hj:j≤l) (hl:l≤2*D) : j≤2*D := by omega
theorem remainingOrderIndependent (q e x : Nat) (h:e∣q) : e∣q*x := by
  obtain ⟨k,hk⟩:=h
  exact ⟨k*x,by rw [hk,Nat.mul_assoc]⟩
theorem signedGateDivisor (j : Int) (h:0<j) : 0<2*j := by omega

end Bgs.ClosedObservatoryJetFinite
