import Std
namespace Bgs.NativeFirstReturnWardGuard

-- Elementary arithmetic; no inference about the complex analytic trace.
theorem remainder_lower_factor (t : Rat) :
    (1+2*t-2*t^2)+3=2*(t+1)*(2-t) := by grind

theorem remainder_upper_factor (t : Rat) :
    3/2-(1+2*t-2*t^2)=2*(t-1/2)^2 := by grind

def signedScore : List (Rat × Rat) → Rat
  | [] => 0
  | (x,s)::xs => x*s + signedScore xs

def positiveMass : List (Rat × Rat) → Rat
  | [] => 0
  | (_,s)::xs => (if 0 ≤ s then s else 0) + positiveMass xs

def negativeMass : List (Rat × Rat) → Rat
  | [] => 0
  | (_,s)::xs => (if 0 ≤ -s then -s else 0) + negativeMass xs

theorem positiveScoreBound (xs : List (Rat × Rat)) (B : Rat)
    (h : ∀ p ∈ xs, 0 ≤ p.1 ∧ p.1 ≤ B) :
    signedScore xs ≤ B * positiveMass xs := by
  induction xs with
  | nil => simp [signedScore, positiveMass]
  | cons p xs ih =>
    rcases p with ⟨x,s⟩
    have hx : 0 ≤ x ∧ x ≤ B := h (x,s) (by simp)
    have ht := ih (fun q hq => h q (by simp [hq]))
    have hs : x*s ≤ B*(if 0 ≤ s then s else 0) := by
      by_cases hh : 0 ≤ s
      · rw [if_pos hh]
        exact Rat.mul_le_mul_of_nonneg_right hx.2 hh
      · have hh' : s ≤ 0 := by grind
        rw [if_neg hh, Rat.mul_zero]
        simpa using Rat.mul_le_mul_of_nonneg_left hh' hx.1
    simp only [signedScore, positiveMass]
    grind

theorem negativeScoreBound (xs : List (Rat × Rat)) (B : Rat)
    (h : ∀ p ∈ xs, -B ≤ p.1 ∧ p.1 ≤ 0) :
    signedScore xs ≤ B * negativeMass xs := by
  induction xs with
  | nil => simp [signedScore, negativeMass]
  | cons p xs ih =>
    rcases p with ⟨x,s⟩
    have hx : -B ≤ x ∧ x ≤ 0 := h (x,s) (by simp)
    have ht := ih (fun q hq => h q (by simp [hq]))
    have hs : x*s ≤ B*(if 0 ≤ -s then -s else 0) := by
      by_cases hh : 0 ≤ -s
      · rw [if_pos hh]
        have hx' : -x ≤ B := by grind
        have hmul := Rat.mul_le_mul_of_nonneg_right hx' hh
        grind
      · have hh' : -s ≤ 0 := by grind
        have ss : 0 ≤ s := by grind
        rw [if_neg hh, Rat.mul_zero]
        simpa using Rat.mul_le_mul_of_nonneg_right hx.2 ss
    simp only [signedScore, negativeMass]
    grind

end Bgs.NativeFirstReturnWardGuard

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.NativeFirstReturnWardGuard.remainder_lower_factor
#print axioms Bgs.NativeFirstReturnWardGuard.remainder_upper_factor
#print axioms Bgs.NativeFirstReturnWardGuard.positiveScoreBound
#print axioms Bgs.NativeFirstReturnWardGuard.negativeScoreBound
