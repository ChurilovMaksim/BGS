import Lean
/-! Structural finite part of the unbounded-burst theorem. There is no
axiom of physical mixing or claim that a finite table proves Yu's estimate. -/
namespace Bgs.UnboundedBurstErasureFinite
def bit : Bool → Nat
| false => 0
| true => 1
def edge (a b : Bool) : Nat := bit (a || b)
def count : List Bool → Nat
| [] => 0
| b::xs => bit b + count xs
def finalBit (a : Bool) : List Bool → Bool
| [] => a
| b::xs => finalBit b xs
def covered (a : Bool) : List Bool → Nat
| [] => 0
| b::xs => edge a b + covered b xs
theorem edgeIncidence (a b : Bool) : edge a b ≤ bit a + bit b := by
 cases a <;> cases b <;> decide
theorem linearIncidence (a : Bool) (xs : List Bool) :
    covered a xs + bit (finalBit a xs) ≤ bit a + 2*count xs := by
 induction xs generalizing a with
 | nil => simp [covered,finalBit,count]
 | cons b xs ih =>
   have h := ih b
   have e := edgeIncidence a b
   simp only [covered,finalBit,count]
   omega
theorem cyclicCover (a : Bool) (xs : List Bool)
    (h : xs.length+1 = covered a xs + edge (finalBit a xs) a) :
    xs.length+1 ≤ 2*(bit a + count xs) := by
 have hp := linearIncidence a xs
 have he := edgeIncidence (finalBit a xs) a
 omega
theorem uniqueSingleGap (a : Bool) (h : edge a a=1) : a=true := by
 cases a <;> simp_all [edge,bit]
theorem eraseZeroNet (A q p u : Int) (h : u=0) :
 A*(q+u)+p=A*q+p := by simp [h]
theorem twoShoreNonzero (A h d k : Int) (e : k=A*h-d) (hd : d≠0) :
 h≠0 ∨ k≠0 := by grind
theorem fullGoodBlocks (q g n : Nat) (h : 2*g≥q) :
 2*(g*n)≥q*n := by
 have t := Nat.mul_le_mul_right n h
 simpa only [Nat.mul_assoc] using t
theorem perBurstTwo (a b k : Nat) :
 (a*b)^k=a^k*b^k := by simp [Nat.mul_pow]
theorem heightEndNonzero (a b : Int) (ha : a≠0) (hb : b≠0) : a*b≠0 := by
 exact Int.mul_ne_zero ha hb
theorem exactTripleNormalization (x y z p q : Rat) :
   (x+p*y)*z + q*z=x*z+p*y*z+q*z := by grind
theorem orderNormInteger (k a b : Int) : (k*a)*(k*b)=k^2*(a*b) := by grind
theorem disjointSumIsPositive (x y : Nat) (hx : 0<x) : 0<x+y := by omega
#print axioms edgeIncidence
#print axioms linearIncidence
#print axioms cyclicCover
#print axioms uniqueSingleGap
#print axioms eraseZeroNet
#print axioms twoShoreNonzero
#print axioms fullGoodBlocks
#print axioms perBurstTwo
#print axioms heightEndNonzero
#print axioms exactTripleNormalization
#print axioms orderNormInteger
#print axioms disjointSumIsPositive
end Bgs.UnboundedBurstErasureFinite
