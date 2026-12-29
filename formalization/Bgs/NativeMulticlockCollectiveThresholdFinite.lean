import Lean

/-! Scoped finite good-order budget and product residual arithmetic, not
physical Gram, Laguerre asymptotics or BGS. -/
namespace Bgs.NativeMulticlockCollectiveThresholdFinite

theorem weightedBadBudget (θ bad cap : Rat) (hθ : 0<θ)
    (h : θ*bad≤cap) : bad≤cap/θ := by
  by_cases hh : bad≤cap/θ
  · exact hh
  · have hlt : cap/θ < bad := by grind
    have hc := (Rat.div_lt_iff hθ).mp hlt
    have hcc : bad*θ≤cap := by simpa [Rat.mul_comm] using h
    grind

theorem goodDegree (R bad cap : Rat) (h : bad≤cap) :
    R-bad≥R-cap := by grind

theorem removeSmall (R bad extra cap drop : Rat) (h₁ : bad≤cap)
    (h₂ : extra≤drop) : R-bad-extra≥R-cap-drop := by grind

theorem ratioProduct (a b c d : Rat) :
    (a/b)*(c/d)=(a*c)/(b*d) := by grind

theorem oneClockBudget (p q : Rat) (hp : 0≤p) (hq : q≤1) :
    p*q≤p := by
  have hh := Rat.mul_le_mul_of_nonneg_left hq hp
  simpa using hh

end Bgs.NativeMulticlockCollectiveThresholdFinite
