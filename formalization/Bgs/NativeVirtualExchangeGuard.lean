import Lean

namespace BGS.NativeVirtualExchangeGuard

-- Signed one-cell cost, in tenths of a logarithmic power.
theorem signedTwoCellExponent : (2 : Nat) * (20 - 1) = 38 := by decide

-- Maximum rank costs (1/100)*(21/10) = 21/1000 in dimensional power.
theorem maximumRankCost : (21 : Nat) * 1000 = 21 * (100 * 10) := by decide

theorem physicalErrorMargin : (200 : Nat) + 21 < 250 := by decide

-- The two-cell phase derivative is quantitatively separated from zero.
theorem reciprocalMultiplierFloor (a : Nat) (h : 5 ≤ a) : 4 * a ≤ 5 * (a - 1) := by
  omega

-- Repartitioning equal source/target tracks does not change a cycle's net delay.
theorem twoCycleCoboundary (d₀ d₁ e₀ e₁ : Int) :
    (d₀ + e₁ - e₀) + (d₁ + e₀ - e₁) = d₀ + d₁ := by omega

theorem threeCycleCoboundary (d₀ d₁ d₂ e₀ e₁ e₂ : Int) :
    (d₀ + e₁ - e₀) + (d₁ + e₂ - e₁) + (d₂ + e₀ - e₂) = d₀ + d₁ + d₂ := by
  omega

end BGS.NativeVirtualExchangeGuard
