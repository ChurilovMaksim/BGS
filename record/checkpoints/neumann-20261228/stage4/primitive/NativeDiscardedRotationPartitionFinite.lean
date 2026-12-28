/-
Exact elementary statements used in the full signed discarded-rotation
partition; no analytic mixing, Ward estimate or limiting theorem is asserted.
-/
import Std

namespace Bgs.NativeDiscardedRotationPartitionFinite

def cycDiff (x : Nat → Int) : Nat → Int
 | 0 => 0
 | k+1 => cycDiff x k + (x (k+1) - x k)

/-- All ordered differences on one cycle have sum zero in the full integer
lift. Applying this independently around the gcd(s,p) cycles gives H_g. -/
theorem sumOfDifferences (x : Nat → Int) (n : Nat) :
    cycDiff x n = x n - x 0 := by
  induction n with
  | zero => simp [cycDiff]
  | succ n ih => rw [cycDiff,ih]; omega

theorem closedDifference (x : Nat → Int) (n : Nat) (close : x n = x 0) :
    cycDiff x n = 0 := by rw [sumOfDifferences,close]; omega

/-- A stencil with row 6,-1,-1 preserves the exact zero-sum subspace at p=5. -/
theorem totalForceFive (a b c d e : Int) :
    (6*a-b-e)+(6*b-a-c)+(6*c-b-d)+(6*d-c-e)+(6*e-d-a)
      = 4*(a+b+c+d+e) := by omega

/-- The two modular syndromes required on every image word at the literal
five-fold pin. This is general in all integer lifts, not an enumeration
of a few residues. The second representative -4 is 37 modulo 41. -/
theorem fiveFoldFirstSyndrome (a b c d e : Int) :
    41 ∣ (6*a-b-e)+10*(6*b-a-c)+100*(6*c-b-d)+1000*(6*d-c-e)+10000*(6*e-d-a) := by
  exact ⟨-244*a-b-10*c-100*d+1439*e, by omega⟩
theorem fiveFoldSecondSyndrome (a b c d e : Int) :
    41 ∣ (6*a-b-e)-4*(6*b-a-c)+16*(6*c-b-d)-64*(6*d-c-e)+256*(6*e-d-a) := by
  exact ⟨-6*a-b+4*c-16*d+39*e, by omega⟩

/-- Exact fifth power identity for every initial vector in the recurrence.
The quotient matrix has nonzero determinant mod 41, not merely a nonzero
entry mod 41, which is essential for the rank-two ramification factor. -/
def step (x : Int × Int) : Int × Int := (x.2, -x.1+6*x.2)
theorem fiveRecurrence (a b : Int) :
    step (step (step (step (step (a,b))))) =
       (a + 41*(-5*a+29*b), b + 41*(-29*a+169*b)) := by
  apply Prod.ext
  · simp [step]; omega
  · simp [step]; omega

theorem fifthDetAndVandermonde :
    ((-5:Int)*169+29*29 = -4) ∧ (((10:Int)-1)*(-4-1)*(-4-10))%41≠0 ∧
    ((10:Nat)^5)%41=1 ∧ ((37:Nat)^5)%41=1 ∧ 10%41≠37%41 := by decide

end Bgs.NativeDiscardedRotationPartitionFinite
