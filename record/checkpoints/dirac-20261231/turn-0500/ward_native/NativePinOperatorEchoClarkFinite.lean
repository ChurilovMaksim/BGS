import Std
/-! Exact summation by parts for cumulative label rounding, and integer
Cauchy--Schwarz pair-count envelopes. Not a formalization of Clark
measures, operator functional calculus or the asymptotic sigma-field. -/
namespace Bgs.NativePinOperatorEchoClark

def increments (prev : Int) (xs : List (Int × Int)) : Int :=
  match xs with
  | [] => 0
  | (next,a) :: r => (next-prev)*a + increments next r

def parts (prev val : Int) (xs : List (Int × Int)) : Int :=
  match xs with
  | [] => 0
  | (next,a) :: r => prev*(val-a) + parts next a r

def endProduct (prev val : Int) (xs : List (Int × Int)) : Int :=
  match xs with
  | [] => prev*val
  | (next,a) :: r => endProduct next a r

/-- Cleared Abel summation; the last cumulative error is zero in the
balanced integer rounding application. -/
theorem cumulativeByParts (xs : List (Int × Int)) (prev val : Int) :
  increments prev xs = endProduct prev val xs - prev*val + parts prev val xs := by
  induction xs generalizing prev val with
  | nil => simp [increments,endProduct,parts]
  | cons p xs ih =>
    rcases p with ⟨next,a⟩
    simp [increments,endProduct,parts,ih next a]
    <;> grind

def leftRight (s : List (Int × Int)) : Int :=
  match s with
  | [] => 0
  | (x,y) :: r => x*y + leftRight r

def pairSquares (s : List (Int × Int)) : Int :=
  match s with
  | [] => 0
  | (x,y) :: r => x*x + y*y + pairSquares r

theorem pointSquare (x y : Int) : 2*(x*y) ≤ x*x+y*y := by
  have hn := Int.sq_nonneg (x-y)
  simp [Int.pow_succ] at hn
  grind

/-- Cyclically matching bins (or arbitrary matching) cannot exceed their
unmatched sum of squared counts in this normalization. -/
theorem binPairUpper (s : List (Int × Int)) : 2*leftRight s ≤ pairSquares s := by
  induction s with
  | nil => simp [leftRight,pairSquares]
  | cons p xs ih =>
    rcases p with ⟨x,y⟩
    have hh := pointSquare x y
    simp [leftRight,pairSquares]
    omega

theorem sublinearWindow (u w h : Nat) (hw : u ≤ w) (hh : w ≤ h) :
  u ≤ h := Nat.le_trans hw hh

end Bgs.NativePinOperatorEchoClark
#print axioms Bgs.NativePinOperatorEchoClark.cumulativeByParts
#print axioms Bgs.NativePinOperatorEchoClark.pointSquare
#print axioms Bgs.NativePinOperatorEchoClark.binPairUpper
#print axioms Bgs.NativePinOperatorEchoClark.sublinearWindow
