import Std
/-! Finite arithmetic kernels for the counting-staircase transport law.
This is not a formalization of continuous transport, the digit CLT, analytic
logarithms, Fourier analysis, or the native asymptotic BGS assertion. -/
namespace Bgs.CountingStaircaseGuard

def tail (l s : Nat) : Nat := if l < s then s else 0

theorem sum_tail (l a b s : Nat) (hs : s ≤ a+b) :
    tail (2*l) s ≤ 2*tail l a + 2*tail l b := by
  by_cases h : 2*l < s
  · by_cases ha : l < a <;> by_cases hb : l < b <;>
      simp [tail, h, ha, hb] <;> omega
  · simp [tail, h]

theorem excess_tail (l s : Nat) : tail (2*l) s ≤ 2*(s-l) := by
  by_cases h : 2*l < s
  · simp [tail,h]; omega
  · simp [tail,h]

/-- The arithmetic envelope in the signed-flux converse. -/
theorem centering_flux (l e a b : Nat) (h₁ : a ≤ 4*l+e) (h₂ : b ≤ 4*l+a) :
    b ≤ 8*l+e := by omega

private def digits : List Nat := List.range 41
private def centeredDigitSquare (d : Nat) : Nat := (max d 20-min d 20)^2

theorem digit_second_moment : (digits.map centeredDigitSquare).foldl (· + ·) 0 = 41*140 := by decide

/-- Cleared variance normalization for the 8 repeated clocks. -/
theorem variance_scale : 8^2 * 140 * 5 = 28 * 40^2 := by decide

/-- Cleared Chernoff scale for eight repeated clocks. -/
theorem hoeffding_scale : 8^2 * 200 = 8 * 1600 := by decide

end Bgs.CountingStaircaseGuard
#print axioms Bgs.CountingStaircaseGuard.sum_tail
#print axioms Bgs.CountingStaircaseGuard.excess_tail
#print axioms Bgs.CountingStaircaseGuard.centering_flux
#print axioms Bgs.CountingStaircaseGuard.digit_second_moment
#print axioms Bgs.CountingStaircaseGuard.variance_scale
#print axioms Bgs.CountingStaircaseGuard.hoeffding_scale
