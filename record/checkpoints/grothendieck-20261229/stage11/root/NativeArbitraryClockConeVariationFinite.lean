import Lean

/-! Scoped finite frozen-cone, product normalization and degree-budget
arithmetic. No analytic contour asymptotics, actual W6, or BGS is formalized. -/
namespace Bgs.NativeArbitraryClockConeVariationFinite

theorem frozenGap (p q y : Rat) :
    p+2*q-(p-2*p*y*y+2*(p+q)*y)=2*(1-y)*(q-p*y) := by grind

theorem frozenPositive (p q y : Rat) (hp : 0≤p) (hpq : p≤q)
    (hy : y≤1) :
    0≤2*(1-y)*(q-p*y) := by
  have hh : p*y≤p := by
    have h := Rat.mul_le_mul_of_nonneg_left hy hp
    simpa using h
  have ha : 0≤2*(1-y) := by grind
  have hb : 0≤q-p*y := by grind
  exact Rat.mul_nonneg ha hb

theorem stationarySquare (q p x : Rat) (h : x*p=(p+q)^2) :
    x*p=p*p+2*p*q+q*q := by grind

theorem totalEnvelopeBudget (A B C : Rat) (h₁ : A≤C) (h₂ : B≤C) :
    A+B≤2*C := by grind

theorem modeResidualPositive (a b : Rat) (ha : 0≤a) (hb : 0≤b) :
    0≤a*b := Rat.mul_nonneg ha hb

end Bgs.NativeArbitraryClockConeVariationFinite
