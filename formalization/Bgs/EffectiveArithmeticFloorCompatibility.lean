import Lean

/-! Finite algebraic controls for the affine-line/Roy-margin transfer.
The external transcendence theorem, root exclusion lengths and analytic
unit-circle perturbation are outside this finite module. -/
namespace Bgs.EffectiveArithmeticFloorCompatibility

theorem twoReadingDegree (n d : Nat) (h : 8*d ≤ n) :
    16*(7*n*d) ≤ 14*n*n := by
  have hh := Nat.mul_le_mul_left (14*n) h
  grind

theorem nativeOnlyChargeDegree (n r p : Nat) (hn : 1 ≤ n) :
    2*((n+1)*r*p) ≤ (2*n+1)*r*(2*p) := by
  have h : n+1 ≤ 2*n+1 := by omega
  have hh := Nat.mul_le_mul_right (r*p) h
  grind

theorem rootExclusionBudget (T r K J : Rat) (h : 8*K*J*r = T) :
    2*K*J*r = T/4 := by grind

theorem geometricBudget (old delta : Rat) (h : old = 1/8-delta) :
    old+delta/2 = 1/8-delta/2 := by grind

theorem additiveLogMargin (old stronger loss : Rat)
    (h : loss ≤ old-stronger) : stronger+loss ≤ old := by grind

end Bgs.EffectiveArithmeticFloorCompatibility
