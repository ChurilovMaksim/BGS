import Lean

/-! Rational checks for the sharp-slab constants and binary-run budget.
No analytic estimates or matrix norm statements are formalized. -/
namespace Bgs.NativePinnedSharpSlabGuard

def a : Rat := 23/10
def base : Rat := 1619/1000

theorem pivotAndRow :
    (1499/1000:Rat) - (251/1000)^2/(145/100) > 145/100 ∧
    (15/10:Rat)^2 + 2*(25/100)^2 < 2376/1000 := by grind

/-- Squared gradient and one-sided endpoint factors, respectively. -/
theorem squaredCosts :
    (1001/1000:Rat)^2 * (1+(2376/1000)/a^2) / (145/100)^2 *
      (a/(8*(999/1000))) < (446/1000)^2 ∧
    (1001/1000:Rat)^2 / (16*(999/1000)*a) < (166/1000)^2 := by
  unfold a
  grind

/-- 2*base-1 is positive and larger than sqrt(5). -/
theorem entropyMargin :
    0 < 2*base-1 ∧ 5 < (2*base-1)^2 ∧
    (446/1000:Rat) + 166/1000 = 612/1000 ∧
    (612/1000:Rat)*base < 991/1000 := by
  unfold base
  grind

theorem binaryMargins :
    (71/1000:Rat) - (1/1000)/a > 70/1000 ∧
    (8:Rat)*(72/1000) + 4/1000 + 1/10^56 < 581/1000 ∧
    (419/1000:Rat) - 144/1000 - 4/1000 - 1/10^56 > 6*(45/1000) ∧
    (6:Rat)*(72/1000) < 419/1000 + 2*(45/1000) - 4/1000 - 1/10^56 := by
  unfold a
  grind

/-- Same-sign case, after multiplication by the common sign. -/
theorem noTriple (d left mid right : Rat)
    (hd : 419/1000 ≤ d) (hl : 45/1000 ≤ left) (hr : 45/1000 ≤ right)
    (hm : mid ≤ 72/1000)
    (he : d + left + right - 4/1000 - 1/10^56 ≤ 6*mid) : False := by grind

/-- Fibonacci budget for a binary run of length n+1. The input is
the two-term recurrence, not a formal counting of trajectory words. -/
def run : Nat → Rat
  | 0 => 2
  | 1 => 4
  | n+2 => run (n+1) + run n

theorem runBound (n : Nat) :
    run n ≤ base^(n+2) ∧ run (n+1) ≤ base^(n+3) := by
  induction n with
  | zero =>
    change (2:Rat) ≤ base^2 ∧ (4:Rat) ≤ base^3
    unfold base
    grind
  | succ n ih =>
    refine ⟨ih.2, ?_⟩
    change run (n+1) + run n ≤ base^(n+4)
    have h := Rat.mul_le_mul_of_nonneg_left
      (show base + 1 ≤ base*base by unfold base; grind)
      (Rat.pow_nonneg (n := n+2) (show 0 ≤ base by unfold base; grind))
    rw [Rat.pow_succ base (n+3)]
    rw [Rat.pow_succ base (n+2)] at ih ⊢
    grind

end Bgs.NativePinnedSharpSlabGuard
