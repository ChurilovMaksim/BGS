import Std

/-! Exact finite ingredients of the seven-letter native obstruction.
The analytic identification of the physical kick and the full representation
theorem are in the mathematical proof, not claimed as formalized here. -/
namespace Bgs.NativeSevenLetterImprimitivityFinite

/-- On the 7h grid, the zero bond congruence cuts exactly one residue mod h. -/
theorem cutEquiv (h x : Int) : (7*h ∣ 7*x) ↔ h ∣ x := by
  constructor
  · rintro ⟨k, hk⟩
    refine ⟨k, ?_⟩
    have hh : 7*x = 7*(h*k) := by simpa [Int.mul_assoc] using hk
    omega
  · rintro ⟨k, rfl⟩
    exact ⟨k, by simp [Int.mul_assoc]⟩

/-- The basis-index displacement changes the block origin, not its position. -/
theorem blockShift (c j h t : Int) :
    c+j*h+t-4*h=c+(j-4)*h+t := by
  simp [Int.sub_mul]; omega

/-- Subtracting the first letter makes the remaining letters invariant under
an arbitrary common shift of the block tuple, including the native minus four. -/
theorem relativeLetters (j d k : Int) : j+d+k-(j+k)=d := by omega

theorem affineCharacter (m j : Int) : 4*m + m*(j-4)=m*j := by
  simp [Int.mul_sub, Int.mul_comm]; omega

/-- The shift by four is a single seven-cycle. -/
theorem fullCycle : ([0, 3, 6, 2, 5, 1, 4] : List Nat).map (fun j => (j+3)%7)
    = [3, 6, 2, 5, 1, 4, 0] := by decide

/-- A tensor diagonal that is constant across any one-letter substitution
is constant on all words of any fixed length, including length zero. -/
theorem diagonalScalar {α β : Type} (f : List α → β)
    (step : ∀ (l r : List α) (x y : α), f (l ++ x :: r) = f (l ++ y :: r)) :
    ∀ (u v : List α), u.length = v.length →
      ∀ p : List α, f (p ++ u) = f (p ++ v) := by
  intro u
  induction u with
  | nil =>
    intro v h p
    have hv : v=[] := List.length_eq_zero_iff.mp (by simpa using h.symm)
    simp [hv]
  | cons x u ih =>
    intro v h p
    cases v with
    | nil => simp at h
    | cons y v =>
      have huv : u.length=v.length := by simpa using h
      calc
        f (p ++ x :: u) = f (p ++ y :: u) := step p u x y
        _ = f (p ++ y :: v) := by
          simpa [List.append_assoc] using ih v huv (p ++ [y])

/-- Denominator-cleared two-letter Hilbert--Schmidt lower bound,
with N²=49+d and d nonnegative. -/
theorem distanceLower (d : Nat) :
    3*(49*(49+d-1)) ≤ 28*(6*(49+d-7)) := by omega

end Bgs.NativeSevenLetterImprimitivityFinite
#print axioms Bgs.NativeSevenLetterImprimitivityFinite.cutEquiv
#print axioms Bgs.NativeSevenLetterImprimitivityFinite.diagonalScalar
#print axioms Bgs.NativeSevenLetterImprimitivityFinite.distanceLower
