import Std
/- Finite algebraic part of the signed occupation polynomial and actual mark kernel. -/
namespace BGS.NativeSignedOccupationGafFinite

def weighted (z : Int) : List (Int × Bool) → Int
  | [] => 1
  | (a,true)::xs => z*a*weighted z xs
  | (a,false)::xs => a*weighted z xs

def amp : List (Int × Bool) → Int
  | [] => 1
  | (a,_)::xs => a*amp xs

def visits : List (Int × Bool) → Nat
  | [] => 0
  | (_,true)::xs => visits xs+1
  | (_,false)::xs => visits xs

/-- Each coherent word gets exactly its own mark power; no probability model. -/
theorem signedWordCount (z : Int) (xs : List (Int × Bool)) :
    weighted z xs = z^(visits xs)*amp xs := by
  induction xs with
  | nil => simp [weighted,visits,amp]
  | cons h xs ih =>
    rcases h with ⟨a,b⟩
    cases b <;> simp [weighted,visits,amp,ih,Int.pow_succ] <;> ac_rfl

/-- A nonzero cyclic homogeneous mark can never have two adjacent zeros:
these are the local forward/backward recurrence implications for any length. -/
theorem recurrenceZeros (a b c : Int) (h : 6*b-a-c=0) :
    (a=0 ∧ b=0 → c=0) ∧ (b=0 ∧ c=0 → a=0) := by omega
end BGS.NativeSignedOccupationGafFinite
