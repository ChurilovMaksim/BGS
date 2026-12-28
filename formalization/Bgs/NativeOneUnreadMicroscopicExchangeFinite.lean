import Std
/- Finite arithmetic and separation guards for df6a0b43, dae6640e and ab875f04.
   No claim to formalize the asymptotic Ward, bridge, or semiclassical bounds. -/
namespace BGS.NativeOneUnreadMicroscopicExchange

/-- Only one center value completes a specified transposition after its partner
    and the full displacement have been recorded. -/
theorem uniqueCompletion {α : Type} (x y b : α) (hx : x = b) (hy : y = b) : x = y := by
  exact hx.trans hy.symm

/-- For nonzero displacement, equality of a signed one-positive, one-negative
    histogram at the old positive site forces the new positive label to agree. -/
theorem singletonHistogram {α : Type} [DecidableEq α] (a b a' b' : α)
    (ab : a ≠ b) (eq : ∀ t : α,
      (if t = a then (1:Int) else 0) - (if t = b then 1 else 0) =
      (if t = a' then 1 else 0) - (if t = b' then 1 else 0)) : a = a' := by
  have H := eq a
  by_cases e : a = a'
  · exact e
  · have l : (if a = a then (1:Int) else 0) = 1 := if_pos rfl
    have r : (if a = b then (1:Int) else 0) = 0 := if_neg ab
    have u : (if a = a' then (1:Int) else 0) = 0 := if_neg e
    rw [l,r,u] at H
    by_cases f : a = b'
    · rw [if_pos f] at H
      exact False.elim ((by decide : (1:Int) - 0 ≠ 0 - 1) H)
    · rw [if_neg f] at H
      exact False.elim ((by decide : (1:Int) - 0 ≠ 0 - 0) H)

/-- Nonadjacent isolated four-step displacements produce exactly the five
    microscopic signed recurrence residues before modular reduction. -/
theorem fixedForce (a b c : Int)
    (h : (a=0 ∧ c=0 ∧ (b=0 ∨ b=4 ∨ b= -4)) ∨
         (b=0 ∧ c=0 ∧ (a=4 ∨ a= -4)) ∨
         (b=0 ∧ a=0 ∧ (c=4 ∨ c= -4))) :
    let r := 6*b-a-c
    r=0 ∨ r=4 ∨ r= -4 ∨ r=24 ∨ r= -24 := by
  dsimp; omega

/-- A homogeneous second-order recurrence propagates every consecutive
    zero pair. The proof uses no division or prime-modulus assumption. -/
theorem recurrenceZeros {α : Type} [Zero α] (u : Nat → α)
    (step : ∀ j, u j = 0 → u (j+1) = 0 → u (j+2) = 0)
    (z : u 0 = 0) (o : u 1 = 0) : ∀ j, u j = 0 := by
  have pairs : ∀ j, u j = 0 ∧ u (j+1) = 0 := by
    intro j
    induction j with
    | zero => exact ⟨z,o⟩
    | succ j ih => exact ⟨ih.2,step j ih.1 ih.2⟩
  exact fun j => (pairs j).1

/-- Recovering a partner from its unique active edge and the current position
    is precisely where the injectivity requirement on active edges is used. -/
theorem partnerUnique {I E : Type} (edge : I → E) (i j k : I)
    (two : ∀ x, edge x = edge i → x = i ∨ x = j)
    (hk : k ≠ i) (h : edge k = edge i) : k = j := by
  rcases two k h with f|f
  · exact False.elim (hk f)
  · exact f

theorem literalTailMargin : (36*4*3*79 : Nat) < (800*50) := by decide
theorem geometricBinMargin : (2*7 : Nat) < 15 := by decide
end BGS.NativeOneUnreadMicroscopicExchange
