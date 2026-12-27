import Std
/-! Exact geometric-tail and nonnegative diagonal guard for the pin-locking
proof. This is not a formalization of the physical transfer or design theory. -/
namespace Bgs.PinLockingFinite

def geom (d n : Int) : Nat → Int
  | 0 => 0
  | k + 1 => d^k + n * geom d n k

theorem geometricTailCleared (d n : Int) (k : Nat) :
    (d - n) * geom d n k = d^k - n^k := by
  induction k with
  | zero => simp [geom]
  | succ k ih =>
    simp only [geom, Int.pow_succ]
    grind

def diagonalWeight (w : List Nat) : Nat :=
  (w.map (fun x => x*x)).sum

/-- A nonnegative off-diagonal term cannot lower a frame-potential diagonal. -/
theorem frameDiagonalFloor (w : List Nat) (dim off : Nat) :
    dim * diagonalWeight w ≤ dim * diagonalWeight w + off := by
  omega

/-- A left/right geometric-tail upper bound survives aggregation. -/
theorem twoEndedBudget (a b M : Nat) (ha : a ≤ M) (hb : b ≤ M) :
    a + b ≤ 2*M := by omega

#print axioms geometricTailCleared
#print axioms frameDiagonalFloor
#print axioms twoEndedBudget
end Bgs.PinLockingFinite
