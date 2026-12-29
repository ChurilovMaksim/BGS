/-
Kernel-only algebra and counting used in native force-Plancherel/window,
divisor-code and multiplex results. Does not formalize any analytic gap.
-/
import Std

namespace Bgs.NativeForcePlancherelBiasFinite

/-- Two consecutive zero differences propagate for every literal order-two
recurrence over an arbitrary coefficient set with a fixed zero. -/
theorem propagatePair {α : Type} (z : α) (step : α → α → α) (s0 : step z z = z)
    (f : Nat → α) (rec : ∀ n, f (n+2) = step (f n) (f (n+1)))
    (i : Nat) (hi : f i = z) (hj : f (i+1) = z) (k : Nat) :
    f (i+k) = z ∧ f (i+k+1) = z := by
  induction k with
  | zero => exact ⟨by simpa using hi, by simpa using hj⟩
  | succ k ih =>
    have h : f (i+k+2) = z := (rec (i+k)).trans (by rw [ih.1, ih.2, s0])
    exact ⟨by simpa [Nat.add_assoc] using ih.2, by simpa [Nat.add_assoc] using h⟩

/-- In a periodic trace this is the full zero word, not just a forward arc. -/
theorem cycleZero {α : Type} (z : α) (step : α → α → α) (s0 : step z z = z)
    (f : Nat → α) (rec : ∀ n, f (n+2) = step (f n) (f (n+1)))
    (i m : Nat) (lt : i < m) (per : ∀ j, f (j+m) = f j)
    (ha : f i = z) (hb : f (i+1) = z) (j : Nat) : f j = z := by
  have hw := (propagatePair z step s0 f rec i ha hb (j+m-i)).1
  have e : i + (j + m - i) = j+m := by omega
  rw [e, per j] at hw
  exact hw

/-- Proof-level interior Hamming count for a whole list of disjoint windows,
without any dependence on the modulus or number of nonzero frequencies. -/
def nz {α : Type} [DecidableEq α] (z : α) (a : α) : Nat := if a = z then 0 else 1

def wt {α : Type} [DecidableEq α] (z : α) : List α → Nat
 | [] => 0
 | a :: xs => nz z a + wt z xs

theorem wt_append {α : Type} [DecidableEq α] (z : α) (u v : List α) :
    wt z (u++v) = wt z u + wt z v := by
  induction u with
  | nil => simp [wt]
  | cons a xs ih => simp only [List.cons_append, wt, ih]; omega

theorem wt_repeat {α : Type} [DecidableEq α] (z a : α) (n : Nat) :
    wt z (List.replicate n a) = n * nz z a := by
  induction n with
  | zero => simp [wt]
  | succ n ih => simp only [List.replicate_succ, wt, ih, Nat.succ_mul]; omega

def interiorList {α : Type} (scale : α → α) (n : Nat) : List α → List α
 | [] => []
 | a :: xs => List.replicate n (scale a) ++ interiorList scale n xs

theorem allInteriorWeights {α : Type} [DecidableEq α]
    (z : α) (scale : α → α) (pres : ∀ a, nz z (scale a) = nz z a)
    (n : Nat) (xs : List α) : wt z (interiorList scale n xs) = n * wt z xs := by
  induction xs with
  | nil => simp [interiorList, wt]
  | cons a xs ih =>
    simp only [interiorList, wt_append, wt_repeat, pres, ih, wt, Nat.mul_add]

/-- At odd composite modulus 9 all nonzero step-constant marks survive the
interior force 4x; the unchecked even-modulus analogue is false. -/
theorem fourModNine :
    (List.range 9).all (fun x => decide ((4*x)%9 = 0) == decide (x=0)) = true := by decide
theorem fourEvenCollision : (4*3)%6 = 0 ∧ 3%6 ≠ 0 := by decide

/-- A common multiplicity colour permutation factors into independent slot
permutations only after forbidding links between *separate* probes. In this
small example two equal-slope two-slot probes have four within-probe matchings
but 24 within-slope matchings. -/
def multisetsFour : List (List Nat) :=
  (List.range 4).flatMap fun a => (List.range 4).flatMap fun b =>
    (List.range 4).flatMap fun c => (List.range 4).map fun d => [a,b,c,d]
def bijFour : List (List Nat) := multisetsFour.filter fun l => decide l.Nodup
theorem fourJointSlots :
    bijFour.length = 24 ∧ (bijFour.filter fun p =>
      (List.range 4).all fun j => decide ((p[j]?.getD 4)/2 = j/2)).length = 4 := by decide

end Bgs.NativeForcePlancherelBiasFinite
