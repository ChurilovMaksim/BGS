import Lean

/-! Exact finite deterministic occupancy, returns and budget checks; not a
formalization of the limiting point-process statement. -/
namespace Bgs.NativeLayeredTransportUncensoredPairFinite

theorem excessSquare (k : Nat) : k*k ≤ (k+1)*k := by
  exact Nat.mul_le_mul_right k (Nat.le_succ k)

theorem excessCount (k : Nat) : 2*k ≤ (k+1)*k := by
  cases k with
  | zero => decide
  | succ k =>
    exact Nat.mul_le_mul_right (k+1) (by omega)

theorem cutoffBudget : (4*(39/10^6)/(41/5)+1/41^3:Rat)<34/10^6 := by grind

theorem polyDerivative (x : Rat) :
 1-x^2+2*x^4/9=(2/9)*(x^2-3/2)*(x^2-3) := by grind

theorem pulseBudget :
 (4*(13/16)*24*15*(22/7)*(39/10^6):Rat)+
 8*(13/16)*24*(34/10^6)+4*(13/16)*(31/1000)^2<153/1000 := by grind

theorem lowerSeparated :
 (48*(4/25:Rat)-4)^2<15 ∧ (392/1000:Rat)^2>153/1000 ∧
 (392/1000+1/10^20:Rat)^2<4/25 := by grind

theorem twoPhaseCost (a b : Rat) : 2*(a^2+b^2)-(a+b)^2=(a-b)^2 := by grind

end Bgs.NativeLayeredTransportUncensoredPairFinite
