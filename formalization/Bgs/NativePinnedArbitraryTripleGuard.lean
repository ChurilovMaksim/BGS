import Lean

/-!
Finite digit-cover arithmetic for arbitrary cyclic encounters.
No claims about signed sums, word norms or limits.
-/

namespace Bgs.NativePinnedArbitraryTripleGuard

def digit (b j x : Nat) : Nat := x / b^j % b

private theorem nextDigit (b x : Nat) (hb : 0 < b) :
    ∃ d < b, (x + d) % b = 0 := by
  have hr := Nat.mod_lt x hb
  by_cases hx : x % b = 0
  · exact ⟨0, hb, by simpa using hx⟩
  · refine ⟨b - x % b, by omega, ?_⟩
    rw [← Nat.mod_add_mod, Nat.add_sub_of_le (Nat.le_of_lt hr), Nat.mod_self]

/-- Higher increments do not change a lower digit. -/
theorem digitStable {b j n : Nat} (hb : 0 < b) (hj : j < n) (x d : Nat) :
    digit b j (x + b^n * d) = digit b j x := by
  obtain ⟨k, hk⟩ := Nat.exists_eq_add_of_le hj
  rw [hk, Nat.pow_add, Nat.pow_succ, Nat.mul_assoc, Nat.mul_assoc]
  unfold digit
  rw [Nat.add_mul_div_left _ _ (Nat.pow_pos hb), Nat.add_mul_mod_self_left]

/-- One common shift for any number of starts, carrying all lower digits. -/
theorem commonShift (b : Nat) (hb : 2 ≤ b) (s : Nat → Nat) (n : Nat) :
    ∃ t < b^n, ∀ j < n, digit b j (s j + t) = 0 := by
  have hp : 0 < b := by omega
  induction n with
  | zero => exact ⟨0, by simp, by simp⟩
  | succ n ih =>
    obtain ⟨t, ht, hold⟩ := ih
    obtain ⟨d, hd, hnew⟩ := nextDigit b ((s n + t) / b^n) hp
    refine ⟨t + b^n * d, ?_, ?_⟩
    · have h := Nat.mul_le_mul_left (b^n) (Nat.succ_le_of_lt hd)
      rw [Nat.mul_succ] at h
      rw [Nat.pow_succ]
      omega
    · intro j hj
      rw [← Nat.add_assoc]
      rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hj) with h | rfl
      · rw [digitStable hp h, hold j h]
      · unfold digit
        rw [Nat.add_mul_div_left _ _ (Nat.pow_pos hp)]
        exact hnew

theorem tripleShift (b : Nat) (hb : 2 ≤ b) (s₀ s₁ s₂ : Nat) :
    ∃ t < b^3, digit b 0 (s₀ + t) = 0 ∧ digit b 1 (s₁ + t) = 0 ∧
      digit b 2 (s₂ + t) = 0 := by
  let s : Nat → Nat := fun j => if j = 0 then s₀ else if j = 1 then s₁ else s₂
  obtain ⟨t, ht, h⟩ := commonShift b hb s 3
  exact ⟨t, ht, h 0 (by decide), h 1 (by decide), h 2 (by decide)⟩

theorem oneSeam {s t m : Nat} (hs : s < m) (ht : t < m) :
    (s + t) % m = s + t ∨ (s + t) % m + m = s + t := by
  by_cases h : s + t < m
  · exact Or.inl (Nat.mod_eq_of_lt h)
  · right
    rw [Nat.mod_eq_sub_mod (Nat.le_of_not_gt h), Nat.mod_eq_of_lt (by omega)]
    omega

theorem distinctDates {s r t m : Nat} (hs : s < m) (hr : r < m) (ht : t < m)
    (hne : s ≠ r) : (s + t) % m ≠ (r + t) % m := by
  have h₁ := oneSeam hs ht
  have h₂ := oneSeam hr ht
  omega

/-- At the true seam use either D or D − m modulo b^n. -/
theorem cyclicCover (b m n : Nat) (hb : 2 ≤ b) (hm : b^n ≤ m)
    (s : Nat → Nat) (hs : ∀ j < n, s j < m) :
    ∃ t < b^n, ∀ j < n,
      let r := (s j + t) % m
      digit b j (r % b^n) = 0 ∨ digit b j ((r + m) % b^n) = 0 := by
  obtain ⟨t, ht, h⟩ := commonShift b hb s n
  refine ⟨t, ht, ?_⟩
  intro j hj
  have hd : digit b j ((s j + t) % b^n) = 0 := by
    have e := digitStable (b := b) (by omega) hj ((s j + t) % b^n) ((s j + t) / b^n)
    rw [Nat.mod_add_div, h j hj] at e
    exact e.symm
  dsimp only
  rcases oneSeam (hs j hj) (Nat.lt_of_lt_of_le ht hm) with e | e
  · exact Or.inl (by rw [e]; exact hd)
  · exact Or.inr (by rw [e]; exact hd)

theorem exponentMargin : (5 : Rat) / 10000 * 1000000 / 12 > 30 := by grind

end Bgs.NativePinnedArbitraryTripleGuard
