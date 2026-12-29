import Lean

/-! A finite Neumann identity for arbitrary additive transitions on functions, with no restriction on the number of states. This is the finite algebra inside the signed-path construction, not an infinite random-path theorem. -/
namespace Bgs.NativeSingleCalendarOracleFinite

def minus {α : Type} (f g : α → Int) : α → Int := fun x => f x - g x

def neg {α : Type} (f : α → Int) : α → Int := fun x => -f x

def trunc {α : Type} (op : (α → Int) → (α → Int)) (g : α → Int) : Nat → α → Int
  | 0 => g
  | n+1 => minus g (op (trunc op g n))

def nextError {α : Type} (op : (α → Int) → (α → Int)) (g : α → Int) : Nat → α → Int
  | 0 => op g
  | n+1 => neg (op (nextError op g n))

theorem successiveDiff {α : Type} (op : (α → Int) → (α → Int))
  (lin : ∀ f g : α → Int, op (minus f g) = minus (op f) (op g))
  (g : α → Int) (n : Nat) : minus (trunc op g n) (trunc op g (n+1)) = nextError op g n := by
  induction n with
  | zero => funext x; change g x - (g x - op g x) = op g x; omega
  | succ n ih =>
    funext x
    have hl := congrFun (lin (trunc op g n) (trunc op g (n+1))) x
    rw [ih] at hl
    change op (nextError op g n) x = op (trunc op g n) x - op (trunc op g (n+1)) x at hl
    change (g x - op (trunc op g n) x) - (g x - op (trunc op g (n+1)) x) = -op (nextError op g n) x
    omega

theorem finiteNeumannResidual {α : Type} (op : (α → Int) → (α → Int))
  (lin : ∀ f g : α → Int, op (minus f g) = minus (op f) (op g))
  (g : α → Int) (n : Nat) (x : α) :
  trunc op g n x + op (trunc op g n) x = g x + nextError op g n x := by
  have t := congrFun (successiveDiff op lin g n) x
  change trunc op g n x - (g x - op (trunc op g n) x) = nextError op g n x at t
  omega

end Bgs.NativeSingleCalendarOracleFinite
