import Lean

namespace Bgs.CoordinateWindingShadow

def step (v : Int × Int) : Int × Int := (3*v.1-4*v.2, -2*v.1+3*v.2)
def area (v w : Int × Int) : Int := v.1*w.2-v.2*w.1

theorem symplectic_invariant (x y : Int × Int) : area (step x) (step y) = area x y := by
  rcases x with ⟨a,b⟩; rcases y with ⟨c,d⟩; simp [step,area]; grind

/-- The nonzero sign in the actual comb character is fixed by this real identity. -/
theorem one_green_step (x y : Int × Int) (n : Int) :
    area (step x) (step (y.1,y.2-n)) - area x y = -n*x.1 := by
  rw [symplectic_invariant]
  rcases x with ⟨a,b⟩; rcases y with ⟨c,d⟩; simp [area]; grind

def partialSum (a : Nat → Int) : Nat → Int
 | 0 => 0
 | k+1 => partialSum a k + a k

theorem closed_green_telescope (A g : Nat → Int) (h : ∀j, A (j+1)-A j = -g j)
    (m : Nat) : A 0-A m=partialSum g m := by
  induction m with
  | zero => simp [partialSum]
  | succ k ih =>
    simp [partialSum]
    have v := h k
    omega

/-- The translated finite-kick symbol has the stated actual recurrence;
in particular the integer source is not placed on the wrong side of L. -/
theorem translated_coordinates (prev now next n : Int)
    (h : 6*now-prev-next=n) :
    step (-4*now,3*now-prev-n)=(-4*next,3*next-now) := by
  apply Prod.ext <;> simp [step] <;> omega

end Bgs.CoordinateWindingShadow

#print axioms Bgs.CoordinateWindingShadow.symplectic_invariant
#print axioms Bgs.CoordinateWindingShadow.one_green_step
#print axioms Bgs.CoordinateWindingShadow.closed_green_telescope
#print axioms Bgs.CoordinateWindingShadow.translated_coordinates
