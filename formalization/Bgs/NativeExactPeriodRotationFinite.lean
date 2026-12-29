import Lean

/-! Finite real-projection Fourier witness and normalized cocycle algebra.
The Anosov shadowing, Dini limiting and compact-group statements are analytic. -/
namespace Bgs.NativeExactPeriodRotationFinite
def dots : List (Rat×Rat) → Rat
 | [] => 0
 | (x,w)::s => x*w+dots s
def weights : List (Rat×Rat) → Rat
 | [] => 0
 | (_,w)::s => w+weights s

theorem supportArc (s : List (Rat×Rat)) (h : ∀ a ∈ s, 1/2 ≤ a.1 ∧ 0 ≤ a.2) :
 weights s/2 ≤ dots s := by
 induction s with
 | nil => simp [weights,dots] <;> grind
 | cons a xs ih =>
  rcases a with ⟨x,w⟩
  have hh := h (x,w) (by simp)
  have ht := ih (fun z hz => h z (by simp [hz]))
  have hp := Rat.mul_le_mul_of_nonneg_right hh.1 hh.2
  simp only [weights,dots]
  grind

theorem cannotBePeriodic (good bad err : Rat) (hgood : err<good)
    (hbad : -err ≤ bad) : good+bad ≠ 0 := by grind

def jumps (f : Rat → Rat) : List Rat → Rat → Rat
 | [], _ => 0
 | x::xs, u => f x-f u+jumps f xs x

theorem closeLoop (f : Rat → Rat) (xs : List Rat) (u : Rat) :
 jumps f (xs++[u]) u = 0 := by
 have general : ∀ (ys : List Rat) (a b : Rat), jumps f (ys++[b]) a=f b-f a := by
  intro ys
  induction ys with
  | nil => intro a b; simp [jumps] <;> grind
  | cons y ys ih => intro a b; simp [jumps,ih] <;> grind
 rw [general]; grind

#print axioms supportArc
#print axioms closeLoop
end Bgs.NativeExactPeriodRotationFinite
