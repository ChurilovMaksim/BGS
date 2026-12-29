import Lean

/-! Finite algebra of the paired deletion, first charged complex Wick signatures,
    and exact finite quadratic leading-cost coefficients. No assertion here
    formalizes asymptotic designs, Gaussian integration or moment indeterminacy. -/
namespace Bgs.OptimalSparseChargeFinite

def fact : Nat → Int
 | 0 => 1
 | n+1 => Int.ofNat (n+1)*fact n

theorem pairedDeletion (a b j : Nat) (ha : j ≤ a) (hb : j ≤ b) :
  ((a-j : Nat) : Int)-((b-j : Nat) : Int) = (a : Int)-(b : Int) ∧
  (a-j)+(b-j)+2*j=a+b := by omega

theorem strictLower (a b j : Nat) (ha : j ≤ a) (hb : j ≤ b) (hj : 0 < j) :
  (a-j)+(b-j)<a+b := by omega

theorem chargedWick21 :
  fact 2-2*fact 1=0 ∧ fact 3-4*fact 2+4*fact 1=2 := by decide

theorem chargedWick31 :
  fact 3-3*fact 2=0 ∧ fact 4-6*fact 3+9*fact 2=6 := by decide

theorem sparseVsFullCube :
  (1/2:Rat)+1/2=1 ∧ (1/6:Rat)+1/2+1/2+1/6=4/3 := by grind

theorem signedPhaseCancellation (s k : Nat) : s*k+1-1=s*k := by omega

end Bgs.OptimalSparseChargeFinite
