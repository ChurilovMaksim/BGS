import Lean

/-! Full finite rational partial trace cyclicity for a multiplier acting in the
traced leg, with arbitrary multiplicity indices; scalar bookkeeping of central
charge. The native Wilson estimates, Lie theory and nuclear bound are not formalized. -/
namespace Bgs.RelativeRectangleBottChargeFinite

def fs {α : Type} : List α → (α → Rat) → Rat
  | [],_ => 0
  | a::xs,f => f a + fs xs f

theorem fsCongr {α : Type} (xs : List α) (f g : α → Rat) (h : ∀ i, f i=g i) : fs xs f=fs xs g := by
  have fg : f=g := funext h
  rw [fg]

theorem fsAdd {α : Type} (xs : List α) (f g : α → Rat) :
  fs xs (fun x => f x+g x)=fs xs f + fs xs g := by
  induction xs with
  | nil => change (0 : Rat) = 0 + 0; grind
  | cons a xs ih => simp only [fs]; rw [ih]; grind

theorem fsZero {α : Type} (xs : List α) : fs xs (fun _ => 0)=0 := by
  induction xs with
  | nil => rfl
  | cons a xs ih => simp only [fs,ih]; grind

theorem fsSwap {α β : Type} (xs : List α) (ys : List β) (f : α → β → Rat) :
  fs xs (fun i => fs ys (f i)) = fs ys (fun j => fs xs (fun i => f i j)) := by
  induction xs with
  | nil => simp only [fs]; exact (fsZero ys).symm
  | cons a xs ih =>
    change fs ys (f a) + fs xs (fun i => fs ys (f i)) =
      fs ys (fun j => f a j + fs xs (fun i => f i j))
    rw [fsAdd, ih]

/-- The outer indices p,q need not agree. -/
theorem partialTraceCyclic {α β : Type} (xs : List α) (w : α → α → Rat)
    (x : α → α → β → β → Rat) (p q : β) :
  fs xs (fun i => fs xs (fun j => w i j * x j i p q)) =
    fs xs (fun i => fs xs (fun j => x i j p q * w j i)) := by
  calc
    _ = fs xs (fun i => fs xs (fun j => w j i * x i j p q)) :=
      fsSwap xs xs (fun i j => w i j * x j i p q)
    _ = _ := fsCongr xs _ _ (fun i => fsCongr xs _ _ (fun j => Rat.mul_comm _ _))

theorem weightedLocalCharge (N t d b k w : Rat) (hN : 0<N)
    (hB : d*b=N*k) (hW : N*w=t*d) : w*b=t*k := by
  have h : N*(w*b)=N*(t*k) := by
    calc
      N*(w*b) = (N*w)*b := by grind
      _ = (t*d)*b := by rw [hW]
      _ = t*(d*b) := by grind
      _ = t*(N*k) := by rw [hB]
      _ = N*(t*k) := by grind
  by_cases a : w*b=t*k
  · exact a
  · by_cases less : w*b < t*k
    · have hpos := Rat.mul_lt_mul_of_pos_left less hN
      grind
    · have hpos := Rat.mul_lt_mul_of_pos_left (show t*k < w*b by grind) hN
      grind

#print axioms fsAdd
#print axioms fsZero
#print axioms fsSwap
#print axioms partialTraceCyclic
#print axioms weightedLocalCharge
end Bgs.RelativeRectangleBottChargeFinite
