import Lean

/-! Exact finite geometry and threshold stability behind the limiting spectral cutoff. -/
namespace Bgs.NativeIntervalCutoffFinite
def ex (c x : Rat) : Rat := if c < x then x-c else 0
def totalEx (c : Rat) : List Rat → Rat
  | [] => 0
  | x::xs => ex c x + totalEx c xs
def countGt (c : Rat) : List Rat → Rat
  | [] => 0
  | x::xs => (if c < x then 1 else 0) + countGt c xs

theorem wrappingGap (c u v : Rat) (hu : 0 ≤ u) (hv : 0 ≤ v) (xs : List Rat) :
    totalEx c ((c+u+v)::xs) = u+v+totalEx c xs := by
  simp only [totalEx,ex]; split <;> grind

theorem oneGap (c d x : Rat) (h : c ≤ d) :
    0 ≤ ex c x - ex d x ∧
    ex c x - ex d x ≤ (d-c)*(if c<x then 1 else 0) := by
  by_cases hc : c<x <;> by_cases hd : d<x <;> simp [ex,hc,hd] <;> grind

theorem movingThreshold (c d : Rat) (h : c ≤ d) (xs : List Rat) :
    0 ≤ totalEx c xs - totalEx d xs ∧
    totalEx c xs - totalEx d xs ≤ (d-c)*countGt c xs := by
  induction xs with
  | nil => simp [totalEx,countGt] <;> grind
  | cons x xs ih =>
    have hh := oneGap c d x h
    simp only [totalEx,countGt]
    grind

#print axioms wrappingGap
#print axioms movingThreshold
end Bgs.NativeIntervalCutoffFinite
