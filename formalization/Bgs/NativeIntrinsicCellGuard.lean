import Mathlib

/-! Finite bounds and arithmetic normalization for the intrinsic half-density
    cell. No formalization of graph regularity or the local signed law. -/
namespace Bgs.NativeIntrinsicCellGuard

theorem holderGraphContraction : (172 : ℕ)^100 * 5829^99 < 1000^199 := by
  native_decide

theorem coneHolderMargin : (6 : ℕ)^3 < 25^2 := by decide

theorem pairNormalization (m l : ℚ) : m^5 / 24 * (2*l)^2 = l^2*m^5/6 := by
  ring

end Bgs.NativeIntrinsicCellGuard
