/-! Boolean arithmetic in the invariant-character criterion.
This does not formalize the lattice extension or Weyl representation. -/
namespace Bgs.InvariantDeckParity

def add : Bool → Bool → Bool := Bool.xor
def mul : Bool → Bool → Bool := Bool.and
def oddRefinement (x y : Bool) : Bool :=
  add (add (mul x y) x) y

theorem zero_iff (x y : Bool) :
    oddRefinement x y = false ↔ x = false ∧ y = false := by
  cases x <;> cases y <;> decide

theorem polarization (a b c d : Bool) :
    add (add (oddRefinement (add a c) (add b d))
      (oddRefinement a b)) (oddRefinement c d) =
    add (mul a d) (mul b c) := by
  cases a <;> cases b <;> cases c <;> cases d <;> decide

theorem invariant (a b c d x y : Bool)
    (h : add (mul a d) (mul b c) = true) :
    oddRefinement (add (mul a x) (mul b y)) (add (mul c x) (mul d y)) =
      oddRefinement x y := by
  cases a <;> cases b <;> cases c <;> cases d <;> cases x <;> cases y <;>
    simp_all [oddRefinement, add, mul] <;> decide

end Bgs.InvariantDeckParity

#print axioms Bgs.InvariantDeckParity.invariant
