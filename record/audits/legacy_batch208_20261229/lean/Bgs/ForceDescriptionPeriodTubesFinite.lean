import Lean

/-! Exact set/entropy arithmetic kernels only; no claim to a Lean proof of the analytic estimate. -/
namespace Bgs.ForceDescriptionPeriodTubes

def firstMask {β : Type} : List (β → Bool) → β → Option Nat
  | [],_ => none
  | f::fs,x => if f x then some 0 else (firstMask fs x).map Nat.succ

/-- Sorting overlapping period masks never counts a witness twice. -/
theorem firstMaskExists {β : Type} (fs : List (β → Bool)) (x : β) :
  (firstMask fs x).isSome = fs.any (fun f => f x) := by
  induction fs with
  | nil => rfl
  | cons f fs ih =>
    cases h : f x <;> simp [firstMask,h,ih,List.any_cons]

/-- Meeting two fibre-coset tubes would put a nonzero homogeneous word
with support at least m/2 inside at most 2t m sites; impossible at t<1/4. -/
theorem sparseRecurrenceCosets (m z d : Nat) (hs : m≤2*z)
    (ht : z≤2*d) (hd : 4*d<m) : False := by omega

/-- The box used in the sharp cover lower bound is not a class with zero
or unbounded force at some coordinates. -/
theorem boxInterior (a b c w : Int) (a₁ : w≤a) (a₂ : a≤2*w)
    (b₁ : w≤b) (b₂ : b≤2*w) (c₁ : w≤c) (c₂ : c≤2*w) :
    2*w≤6*a-b-c ∧ 6*a-b-c≤10*w := by omega

/-- Covering each orbit costs only its kernel degree. -/
theorem unionCounting (N cap k d : Nat) (h : N≤cap*k) (hd : k≤d) :
    N≤cap*d := Nat.le_trans h (Nat.mul_le_mul_left cap hd)
end Bgs.ForceDescriptionPeriodTubes
