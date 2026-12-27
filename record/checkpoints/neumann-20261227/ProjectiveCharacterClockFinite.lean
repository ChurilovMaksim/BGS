import Std
/-! Exact integer centered-clock arithmetic and denominator-cleared rank
obstruction. No assertion about physical eigenphase spacing is formalized. -/
namespace Bgs.ProjectiveCharacterClockFinite

def sumLinear : Nat → Int
  | 0 => 0
  | n + 1 => sumLinear n + (n : Int)

def sumSquares : Nat → Int
  | 0 => 0
  | n + 1 => sumSquares n + (n : Int)^2

theorem linearFormula (n : Nat) :
    2*sumLinear n = (n : Int)*((n : Int)-1) := by
  induction n with
  | zero => simp [sumLinear]
  | succ n ih =>
    simp only [sumLinear, Int.ofNat_succ]
    grind

theorem squareFormula (n : Nat) :
    6*sumSquares n = (n : Int)*((n : Int)-1)*(2*(n : Int)-1) := by
  induction n with
  | zero => simp [sumSquares]
  | succ n ih =>
    simp only [sumSquares, Int.ofNat_succ]
    grind

/-- Three times sum (2j-(B-1))^2 = B(B^2-1), from the two
polynomial sums, with no division or floating arithmetic. -/
theorem centeredTwiceClockFormula (B : Nat) :
    3*(4*sumSquares B - 4*((B : Int)-1)*sumLinear B
       + (B : Int)*((B : Int)-1)^2) = (B : Int)*((B : Int)^2-1) := by
  have H1 := linearFormula B
  have H2 := squareFormula B
  grind

/-- Clearing a positive clock denominator in a Gram norm lower bound. -/
theorem rankFloorCleared (D B gram : Nat)
    (h : D ≤ B*(gram+1)) : D ≤ B*gram+B := by
  rw [Nat.mul_add] at h
  simpa using h

#print axioms linearFormula
#print axioms squareFormula
#print axioms centeredTwiceClockFormula
#print axioms rankFloorCleared
end Bgs.ProjectiveCharacterClockFinite
