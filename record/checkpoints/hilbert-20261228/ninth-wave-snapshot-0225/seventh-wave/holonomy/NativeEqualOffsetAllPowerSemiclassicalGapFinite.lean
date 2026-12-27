import Std

/-! Exact finite arithmetic guards for one admissible semiclassical cutoff
and the native transported-field spanning coefficients. This does not
formalize the smooth-torus inverse-function, Sobolev, or Egorov arguments. -/
namespace Bgs.NativeEqualOffsetAllPowerSemiclassicalGapFinite

def hop1 (a b : Int) : Int := 3*a-4*b
def hop2 (a b : Int) : Int := 17*a-24*b
def sourceHop (h : Int → Int → Int) (a : Fin 3) (b : Fin 19) : Int :=
  h ((a.val : Int)-1) ((b.val : Int)-9)

theorem directClassicalMixedFirst :
  ∀ a : Fin 3, ∀ b : Fin 19, sourceHop hop1 a b=7 → a.val=2 ∧ b.val=8 := by decide
theorem directClassicalMixedSecond :
  ∀ a : Fin 3, ∀ b : Fin 19, sourceHop hop2 a b=7 → a.val=0 ∧ b.val=8 := by decide
theorem directClassicalPositionFirst :
  ∀ a : Fin 3, ∀ b : Fin 19, ∀ j : Fin 3,
    (j.val=1 ∨ j.val=2) →
      sourceHop hop1 a b= -4*(j.val : Int) → a.val=1 ∧ b.val=9+j.val := by decide
theorem directClassicalPositionNoSecond :
  ∀ a : Fin 3, ∀ b : Fin 19, ∀ j : Fin 3,
    (j.val=1 ∨ j.val=2) →
      sourceHop hop2 a b ≠ -4*(j.val : Int) := by decide

/-- The selected mixed modes and robust phase detection have strict margins. -/
theorem classicalPrimitiveWords :
  (5*(-4)+3*7 : Int)=1 ∧ (5*3+3*(-5) : Int)=0 ∧
  (7*(-4)+4*7 : Int)=0 ∧ (7*3+4*(-5) : Int)=1 := by decide
theorem positionSecondPhaseMargin : (198 : Nat)*100>102*101 := by decide

/-- For p=3/4 and alpha=13/20, the concentration exponent is -1/40
and the cubic Egorov exponent is -1/20. -/
theorem cutoffTailExponent : (40 : Int)-26-15= -1 := by decide
theorem cutoffEgorovExponent : (3*13-2*20 : Int)= -1 := by decide
theorem cutoffAliasExponent : (3*13-3*20 : Int)= -21 := by decide
theorem cutoffTimeGridExponent : (13-20 : Int)= -7 := by decide
theorem heisenbergDecayExponent : (4-3 : Nat)=1 := by decide
theorem sobolevDerivativeBudget : (3+3 : Nat)=6 := by decide

/-- Dimension four needs alias Sobolev order strictly above two. -/
theorem aliasSummability : (2*3 : Nat)>4 := by decide
theorem aliasShellFiniteChecks :
  ∀ m : Fin 32, (2*(m.val+1)+1)^4-(2*(m.val+1)-1)^4
         =64*(m.val+1)^3+16*(m.val+1) := by decide

end Bgs.NativeEqualOffsetAllPowerSemiclassicalGapFinite
