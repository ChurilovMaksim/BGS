import Lean

/-! Exact index certificates only. No analytic trace formula, pressure bound,
positivity integral, or form-factor asymptotic is formalized here. -/

namespace BGS.DimensionWindowPressureCap

/-- Twice a Fejér block coefficient (with denominator 2K) covers 1. -/
theorem fejer_block_weight (k j : Nat) (hj : j < k) :
    2 * k ≤ 2 * (2 * k - j) := by
  omega

/-- In a consecutive odd window this many integer clocks are sufficient. -/
theorem odd_window_span (x j y : Nat) (hj : j < y) :
    x + 2 * j < x + 2 * y := by
  omega

/-- Clearing the endpoint taper denominator after reversing the clock. -/
theorem reverse_taper (h s : Nat) (hs : s ≤ h) :
    h - (h - s) = s := by
  omega

/-- A positive remaining clock never reaches the excluded endpoints. -/
theorem reverse_interior (h s : Nat) (hs : 0 < s) (hsh : s < h) :
    0 < h - s ∧ h - s < h := by
  omega

end BGS.DimensionWindowPressureCap
