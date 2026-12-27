import Std
import Std.Tactic

/-! Scoped arithmetic in the alternating diagram count and triangular
Laguerre norm. No formalization of graph maps, characters, native transfer,
weighted integrals or small-ball asymptotics. -/
namespace Bgs.HarmonicLaguerreFinite

theorem changedCycleEdges (k : Nat) (hk : 2≤k) : k≤2*(k-1) := by omega

def sumNat : Nat → Nat
  | 0 => 0
  | n+1 => sumNat n + (n+1)

def sumSquares : Nat → Nat
  | 0 => 0
  | n+1 => sumSquares n + (n+1)*(n+1)

def triangularChecks (k : Nat) : Bool :=
  2*sumNat (k+1)==(k+1)*(k+2) &&
  6*sumSquares (k+1)==(k+1)*(k+2)*(2*k+3)

theorem triangularFinite : (List.range 101).all triangularChecks = true := by decide

/-- Lower denominator for the triangular normalized-square norm. -/
theorem triangularNormLower (k : Nat) : 3*(k+2)≤2*(2*k+3) := by omega

theorem triangularNormUpper (k : Nat) : 2*(2*k+3)≤4*(k+2) := by omega

#print axioms changedCycleEdges
#print axioms triangularFinite
#print axioms triangularNormLower
#print axioms triangularNormUpper
end Bgs.HarmonicLaguerreFinite
