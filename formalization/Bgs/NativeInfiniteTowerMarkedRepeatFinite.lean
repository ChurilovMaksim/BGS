import Mathlib.Tactic

/-! Exact bounded-digit resonance scale for arbitrary finite length, rational
exponent margins and the divisor prefactor inequality. The probabilistic
covering, full analytic W17 comparison and spectral completion are not
formalized in this file. -/
namespace Bgs.NativeInfiniteTowerMarkedRepeatFinite

def wordValue : List ℤ → ℤ
  | [] => 0
  | x :: xs => x + 41 * wordValue xs

theorem signed_digit_magnitude (a : List ℤ)
    (ha : ∀ x ∈ a, -1 ≤ x ∧ x ≤ 1) :
    40 * |wordValue a| ≤ (41 : ℤ)^a.length - 1 := by
  induction a with
  | nil => simp [wordValue]
  | cons x xs ih =>
    have hx := ha x (by simp)
    have htail : ∀ t ∈ xs, -1 ≤ t ∧ t ≤ 1 := by
      intro t ht
      exact ha t (by simp [ht])
    have hxabs : |x| ≤ 1 := abs_le.mpr hx
    have habs : |x + 41 * wordValue xs| ≤ 1 + 41 * |wordValue xs| := by
      calc
        _ ≤ |x| + |41 * wordValue xs| := abs_add_le _ _
        _ ≤ _ := by simpa [abs_mul] using add_le_add_right hxabs (41 * |wordValue xs|)
    simp only [wordValue, List.length_cons, pow_succ]
    have ht := ih htail
    omega

theorem append_high_digit (a : List ℤ) (e : ℤ) :
    wordValue (a ++ [e]) = wordValue a + (41 : ℤ)^a.length * e := by
  induction a with
  | nil => simp [wordValue]
  | cons x xs ih =>
    simp [wordValue, ih, pow_succ]
    ring

theorem highest_resonance_scale (a : List ℤ) (e : ℤ)
    (ha : ∀ x ∈ a, -1 ≤ x ∧ x ≤ 1)
    (he : e = -1 ∨ e = 1)
    (hp : 0 < wordValue (a ++ [e])) :
    e = 1 ∧
    39 * (41 : ℤ)^a.length < 40 * wordValue (a ++ [e]) ∧
    40 * wordValue (a ++ [e]) < 41 * (41 : ℤ)^a.length := by
  have hb := signed_digit_magnitude a ha
  have hpos : 0 < (41 : ℤ)^a.length := by positivity
  have hupper : wordValue a ≤ |wordValue a| := le_abs_self _
  have hlower : -|wordValue a| ≤ wordValue a := neg_abs_le _
  rw [append_high_digit] at hp ⊢
  rcases he with he | he
  · subst e
    simp at hp ⊢
    omega
  · subst e
    simp at hp ⊢
    constructor <;> omega

theorem centered_repeat_margin (k : ℤ) (hk : k ≥ 2) :
    (2*(5-2)*(k-1) : ℤ) ≥ 6 := by omega

theorem final_rate_margin (c : ℚ) :
    c-8/10000 < c-7/10000 ∧ c-8/10000 > c-1/1000 := by
  constructor <;> linarith

theorem divisor_prefactor (e D : ℚ) (he : 1 ≤ e) (hD : e ≤ D) :
    D/e ≤ 1+(D-e) := by
  have hp : 0 < e := by linarith
  apply (div_le_iff₀ hp).2
  have h := mul_nonneg (by linarith : 0 ≤ e-1) (by linarith : 0 ≤ D-e)
  nlinarith

#print axioms signed_digit_magnitude
#print axioms append_high_digit
#print axioms highest_resonance_scale
#print axioms centered_repeat_margin
#print axioms final_rate_margin
#print axioms divisor_prefactor
end Bgs.NativeInfiniteTowerMarkedRepeatFinite
