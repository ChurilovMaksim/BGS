import Lean
/-! Bounded finite algebra/arithmetic controls for the paired-rank failure,
    chiral clock and fixed-seed polynomial-time packet sources. This is not
    a formalization of native holonomies, analytic Fredholm, Atiyah, Gibbs,
    Sobolev, entropy, or actual singular-rank decay. -/
namespace Bgs.NativePairedChiralRankFinite

theorem centerTriangle (a b c : Rat) :
  2*(a-c)^2 + 2*(b-c)^2 - (a-b)^2 = (a+b-2*c)^2 := by grind

theorem centerComplexTriangle (a1 a2 b1 b2 c1 c2 : Rat) :
  2*((a1-c1)^2+(a2-c2)^2) + 2*((b1-c1)^2+(b2-c2)^2)
    - ((a1-b1)^2+(a2-b2)^2) = (a1+b1-2*c1)^2+(a2+b2-2*c2)^2 := by grind

theorem parityFactor (x y : Rat) : (1+x)*(1+y)-1=x+y+x*y := by grind

theorem wardQuadratic (a b : Rat) : 2*a^2+2*b^2-(a+b)^2=(a-b)^2 := by grind

theorem pellIdentity (a b : Rat) : (a+b)*(a-b)=a^2-b^2 := by grind

theorem baseScaleMargin : (15001 : Nat)*10 < 999*151 := by decide

theorem intrinsicScaleMargin : (9995 : Nat) < 10000-2*2 := by decide

theorem nativeRareFourierMargin : (10000 : Nat)+2 < 20000 := by decide

theorem nativeNuclearMargin : (4100 : Nat) < 4999 := by decide

-- B^5 - I = 41 C, determinant C = -4; explicit exact finite integer controls.
theorem nativeB5Divisibility :
  (3362 : Int)=41*82 ∧ (2378 : Int)=41*58 ∧ (4756 : Int)=41*116 ∧
    (82 : Int)*82-58*116= -4 := by decide

theorem nativeCdetUnit : (-4 : Int) % 41 ≠ 0 := by decide

theorem nativeEigenOrder :
    ((37 : Nat)^5 % 41=1) ∧ ((10 : Nat)^5 % 41=1) ∧
    (37 : Nat)≠1 ∧ (10 : Nat)≠1 := by decide

theorem nativePlusNoRoot :
    (List.range 5).all (fun k => ((37 : Nat)^k % 41 != 40) && ((10 : Nat)^k % 41 != 40)) = true := by decide

theorem directSumCauchyPair (a b : Rat) : 2*(a^2+b^2)-(a+b)^2=(a-b)^2 := by grind

#print axioms centerTriangle
#print axioms centerComplexTriangle
#print axioms parityFactor
#print axioms wardQuadratic
#print axioms pellIdentity
#print axioms baseScaleMargin
#print axioms intrinsicScaleMargin
#print axioms nativeRareFourierMargin
#print axioms nativeNuclearMargin
#print axioms nativeB5Divisibility
#print axioms nativeCdetUnit
#print axioms nativeEigenOrder
#print axioms nativePlusNoRoot
#print axioms directSumCauchyPair
end Bgs.NativePairedChiralRankFinite
