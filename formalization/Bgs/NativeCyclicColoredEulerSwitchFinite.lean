import Lean

/-! Finite Boolean seam/chronological switch accounting for two sheets.
No asymptotic probability, hyperbolic, or analytic theorem is formalized here. -/
namespace Bgs.NativeCyclicColoredEulerSwitchFinite

def walk : List Bool → Bool → Bool
  | [], s => s
  | t :: ts, s => walk ts (if t then !s else s)

theorem walk_append (xs ys : List Bool) (s : Bool) :
    walk (xs ++ ys) s = walk ys (walk xs s) := by
  induction xs generalizing s with
  | nil => rfl
  | cons h t ih => simp only [List.cons_append, walk]; apply ih

theorem complementary (xs : List Bool) (s : Bool) :
    walk xs (!s) = !(walk xs s) := by
  induction xs generalizing s with
  | nil => rfl
  | cons h t ih =>
    cases h with
    | false => simpa [walk] using ih s
    | true => simpa [walk] using ih (!s)

theorem switchOnce (xs : List Bool) (s : Bool) :
    walk (true :: xs) s = !(walk xs s) := by
  simp only [walk, if_true]; exact complementary xs s

theorem switchTwice (xs : List Bool) (s : Bool) :
    walk (true :: true :: xs) s = walk xs s := by cases s <;> rfl

theorem uniqueContinuation (xs : List Bool) (s : Bool) :
    walk (false :: xs) s ≠ walk (true :: xs) s := by
  rw [switchOnce]; change walk xs s ≠ !(walk xs s)
  cases walk xs s <;> decide

def countEven (xs : List (List Bool)) : Nat := (xs.filter (fun t => !(walk t false))).length

def chooseLast (xs : List (List Bool)) : List (List Bool) :=
  xs.flatMap (fun x => [false :: x, true :: x])

theorem chooseHalf (xs : List (List Bool)) : countEven (chooseLast xs) = xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    change countEven ((false :: x) :: (true :: x) :: chooseLast xs) = xs.length + 1
    unfold countEven at *
    rw [List.filter_cons, List.filter_cons]
    have ht : walk x true = !(walk x false) := complementary x false
    cases h : walk x false <;> simp [walk, ht, h, ih]

theorem completeRootFactor (k h m : Nat) (hm : k*h=m) : h*k=m := by
  rw [Nat.mul_comm]; exact hm

end Bgs.NativeCyclicColoredEulerSwitchFinite
#print axioms Bgs.NativeCyclicColoredEulerSwitchFinite.chooseHalf
#print axioms Bgs.NativeCyclicColoredEulerSwitchFinite.walk_append
