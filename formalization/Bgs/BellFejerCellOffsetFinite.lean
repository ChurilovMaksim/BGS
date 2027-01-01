import Lean

/-! Finite exact overlap and cyclic second-difference arithmetic. -/
namespace Bgs.BellFejerCellOffsetFinite

def sqSum : Nat → Nat
  | 0 => 0
  | n+1 => sqSum n+(n+1)*(n+1)

theorem sixSquares (n : Nat) : 6*sqSum n=n*(n+1)*(2*n+1) := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [sqSum]; grind

theorem fejerDiagonal (n : Nat) :
    3*((n+1)*(n+1)+2*sqSum n)=(n+1)*(2*(n+1)*(n+1)+1) := by
  have h := sixSquares n
  grind

def kernel (M h : Int) := (M-h)*(M-h)+h*h

theorem lapInside (M h : Int) : 2*kernel M h-kernel M (h-1)-kernel M (h+1) = -4 := by
  unfold kernel
  grind

theorem lapAtZero (M : Int) : 2*kernel M 0-kernel M (M-1)-kernel M 1=4*M-4 := by
  unfold kernel
  grind

theorem diagonalMass (n h : Rat) : n*n*(h*h)=(n*h)*(n*h) := by grind

#print axioms sixSquares
#print axioms fejerDiagonal
#print axioms lapInside
#print axioms lapAtZero
#print axioms diagonalMass
end Bgs.BellFejerCellOffsetFinite
