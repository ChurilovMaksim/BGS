import Lean

/-! Exact scalar and marker guards for the open-slab estimate.
No contour integral, matrix estimate or asymptotic claim. -/
namespace Bgs.NativePinnedOpenSlabGuard

/-- Once an image digit and its lift difference are known, the next
digit in 0,...,3 and the Poisson index are unique. -/
theorem digitUnique (a b c n m : Int) (hb : 0 ≤ b ∧ b < 4)
    (hc : 0 ≤ c ∧ c < 4) (h : a-3*b-4*n = a-3*c-4*m) :
    b = c ∧ n = m := by omega

theorem pivotStep (p : Rat) (h : 144/100 ≤ p) :
    144/100 < 149/100 - 1/(16*p) := by
  have hp : 16*p ≠ 0 := by grind
  have he := Rat.div_mul_cancel (a := 1) hp
  apply Rat.lt_of_mul_lt_mul_right (c := 16*p) _ (by grind)
  grind

def pivot : Nat → Rat
  | 0 => 149/100
  | n+1 => 149/100 - 1/(16*pivot n)

theorem pivotLower (n : Nat) : 144/100 < pivot n := by
  induction n with
  | zero => rw [pivot]; grind
  | succ n ih => exact pivotStep _ (Rat.le_of_lt ih)

/-- Product of the pivots, with the empty product equal to one. -/
def minor : Nat → Rat
  | 0 => 1
  | n+1 => minor n * pivot n

theorem continuant (n : Nat) :
    minor (n+2) = 149/100 * minor (n+1) - 1/16 * minor n := by
  have hp := pivotLower n
  have hz : pivot n ≠ 0 := by grind
  rw [minor, minor, pivot]
  grind

theorem minorLower (n : Nat) : (144/100:Rat)^n ≤ minor n := by
  induction n with
  | zero => rw [minor, Rat.pow_zero]; exact Rat.le_refl
  | succ n ih =>
    rw [minor, Rat.pow_succ]
    have hn := Rat.pow_nonneg (n := n) (show (0:Rat) ≤ 144/100 by grind)
    exact Rat.le_trans (Rat.mul_le_mul_of_nonneg_right ih (by grind))
      (Rat.mul_le_mul_of_nonneg_left (Rat.le_of_lt (pivotLower n)) (Rat.le_trans hn ih))

theorem amplitudeMargin :
    (12/10:Rat)^2 = 144/100 ∧
    (2:Rat)*(1/2)*(1001/1000)/(12/10) < 84/100 := by grind

/-- Rational version of the loss implication, with supplied
nonnegative roots x and y. A comparison error at most 1/4 suffices. -/
theorem escapeLoss (R d x y : Rat) (hR : 1 ≤ R) (hd : 0 ≤ d)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hx2 : x*x = 1-d) (hy2 : y*y = 4*R*d/3)
    (h : x ≤ 1/4 + 2*y) : 1 ≤ 12*R*d := by
  by_cases hc : 1 ≤ 12*R*d
  · exact hc
  have hm := Rat.mul_le_mul_of_nonneg_right hR hd
  have hu : y ≤ 1/3 := by
    by_cases hh : y ≤ 1/3
    · exact hh
    have hh' : 1/3 ≤ y := by grind
    have := Rat.mul_le_mul_of_nonneg_right hh' hy
    grind
  have hv : x ≤ 11/12 := by grind
  have := Rat.mul_le_mul_of_nonneg_right hv hx
  grind

/-- A periodic lift is allowed. At equality the two runs are adjacent,
so the earlier run already enforces the second exclusion. -/
def starts {α : Type u} (x : Int → α) (s r : Int) (a : α) : Prop :=
  x (s-1) ≠ a ∧ ∀ j, s ≤ j → j < s+r → x j = a

theorem compatible {α : Type u} (x : Int → α) (s t r : Int) (a b : α)
    (hst : s < t) (ha : starts x s r a) (hb : starts x t r b) :
    s+r ≤ t ∧ (s+r = t → a ≠ b) := by
  have hlast (ht : t ≤ s+r) : a ≠ b := by
    rw [← ha.2 (t-1) (by omega) (by omega)]
    exact hb.1
  constructor
  · by_cases h : s+r ≤ t
    · exact h
    exact False.elim (hlast (by omega) ((ha.2 t (by omega) (by omega)).symm.trans
      (hb.2 t (by omega) (by omega))))
  · intro h
    exact hlast (by omega)

end Bgs.NativePinnedOpenSlabGuard
