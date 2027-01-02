import Std

/-! Exact finite color sum for relative cycles. Integer weights suffice
as a finite constituent; no analytic endpoint or shadowing result is assumed. -/
namespace Bgs.OpenFlightColorFinite

def walk {α : Type} (p : α → α) : Nat → α → α
| 0,i => i
| n+1,i => p (walk p n i)

theorem color_invariant {α β : Type} (p : α → α) (color : α → β)
    (link : ∀ i, color (p i) = color i) (n : Nat) (i : α) :
    color (walk p n i) = color i := by
  induction n with
  | zero => rfl
  | succ n ih => exact (link _).trans ih

def weightSum : List Int → Int
| [] => 0
| x::xs => x + weightSum xs

theorem weightSum_append (xs ys : List Int) :
   weightSum (xs ++ ys) = weightSum xs + weightSum ys := by
  induction xs with
  | nil => simp [weightSum]
  | cons a xs ih => simp [weightSum, ih, Int.add_assoc]

theorem weightSum_scaled (x : Int) (xs : List Int) :
    weightSum (xs.map (fun v => x * v)) = x * weightSum xs := by
  induction xs with
  | nil => simp [weightSum]
  | cons a xs ih => simp [weightSum, ih, Int.mul_add]

def cross : List Int → List Int → List Int
| [],_ => []
| a::as,bs => (bs.map (fun b => a*b)) ++ cross as bs

theorem independent_product (xs ys : List Int) :
    weightSum (cross xs ys) = weightSum xs * weightSum ys := by
  induction xs with
  | nil => simp [cross, weightSum]
  | cons a xs ih => simp [cross, weightSum_append, weightSum_scaled, ih, weightSum, Int.add_mul]

def assignments : List (List Int) → List Int
| [] => [1]
| a::as => cross a (assignments as)

def cycleSums : List (List Int) → Int
| [] => 1
| a::as => weightSum a * cycleSums as

theorem linked_color_sum (ws : List (List Int)) :
    weightSum (assignments ws) = cycleSums ws := by
  induction ws with
  | nil => simp [assignments, cycleSums, weightSum]
  | cons a ws ih => simp [assignments, cycleSums, independent_product, ih]

theorem empty_cycle_zero (ws : List (List Int)) :
    weightSum (assignments ([]::ws)) = 0 := by simp [assignments, cross, weightSum]

end Bgs.OpenFlightColorFinite
#print axioms Bgs.OpenFlightColorFinite.color_invariant
#print axioms Bgs.OpenFlightColorFinite.weightSum_append
#print axioms Bgs.OpenFlightColorFinite.weightSum_scaled
#print axioms Bgs.OpenFlightColorFinite.independent_product
#print axioms Bgs.OpenFlightColorFinite.linked_color_sum
#print axioms Bgs.OpenFlightColorFinite.empty_cycle_zero

/-! Universal form: no positivity, commutativity of multiplication, or
probability law on the colors. The product order in each assignment is fixed.
Every unital ring, in particular the scalar field of the connector, supplies
these laws. The transfer from a physical trajectory library is not assumed. -/
namespace Bgs.OpenFlightColorFinite.Universal

structure Laws (S : Type) where
  z : S
  e : S
  plus : S → S → S
  times : S → S → S
  plus_assoc : ∀ a b c, plus (plus a b) c = plus a (plus b c)
  zero_plus : ∀ a, plus z a = a
  plus_zero : ∀ a, plus a z = a
  zero_times : ∀ a, times z a = z
  times_zero : ∀ a, times a z = z
  right_distrib : ∀ a b c, times (plus a b) c = plus (times a c) (times b c)
  left_distrib : ∀ a b c, times a (plus b c) = plus (times a b) (times a c)

variable {S : Type} (L : Laws S)
def addAll : List S → S
| [] => L.z
| a::as => L.plus a (addAll as)
def pairs : List S → List S → List S
| [],_ => []
| a::as,bs => (bs.map (fun b => L.times a b)) ++ pairs as bs
def choices : List (List S) → List S
| [] => [L.e]
| a::as => pairs L a (choices as)
def orderedProduct : List (List S) → S
| [] => L.e
| a::as => L.times (addAll L a) (orderedProduct as)
theorem addAll_append (as bs : List S) :
    addAll L (as++bs)=L.plus (addAll L as) (addAll L bs) := by
  induction as with
  | nil => simp [addAll,L.zero_plus]
  | cons a as ih => simp [addAll,ih,L.plus_assoc]
theorem addAll_scale (a : S) (bs : List S) :
    addAll L (bs.map (fun b => L.times a b))=L.times a (addAll L bs) := by
  induction bs with
  | nil => simp [addAll,L.times_zero]
  | cons b bs ih => simp [addAll,ih,L.left_distrib]
theorem pairs_sum (as bs : List S) :
    addAll L (pairs L as bs)=L.times (addAll L as) (addAll L bs) := by
  induction as with
  | nil => simp [addAll,pairs,L.zero_times]
  | cons a as ih =>
    simp [pairs,addAll_append,addAll_scale,ih,addAll,L.right_distrib]
theorem complete_linked_transform (ws : List (List S)) :
    addAll L (choices L ws)=orderedProduct L ws := by
  induction ws with
  | nil => simp [choices,orderedProduct,addAll,L.plus_zero]
  | cons a ws ih => simp [choices,orderedProduct,pairs_sum,ih]
end Bgs.OpenFlightColorFinite.Universal
#print axioms Bgs.OpenFlightColorFinite.Universal.addAll_append
#print axioms Bgs.OpenFlightColorFinite.Universal.addAll_scale
#print axioms Bgs.OpenFlightColorFinite.Universal.pairs_sum
#print axioms Bgs.OpenFlightColorFinite.Universal.complete_linked_transform
