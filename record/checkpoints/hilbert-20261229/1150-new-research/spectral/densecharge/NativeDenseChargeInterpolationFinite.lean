import Lean
/-! Finite insertion, sole-favorable assignment and grouped-clock arithmetic. Does not formalize Galois, LW or matrix asymptotics. -/
namespace Bgs.DenseChargeInterpolation

theorem extremeSwap (a b u v : Int) : (a*v+b*u)-(a*u+b*v)=(b-a)*(u-v) := by grind

theorem increases (a b u v : Int) (ha : a<b) (hb : v<u) : 0<(b-a)*(u-v) := by
  exact Int.mul_pos (by omega) (by omega)

theorem oneHit (z : Nat → Int) (h : ∀ i j, i<j → z i<z j) (i j : Nat) (t : Int)
  (ha : z i=t) (hb : z j=t) : i=j := by
  by_cases c : i<j
  · have hh:=h i j c; omega
  · by_cases d : j<i
    · have hh:=h j i d; omega
    · omega

theorem extremeBlock (N m : Int) (h : 2*m≤N) : N≤2*(N-m+1) := by omega

theorem favorableAssignment (total bad good : Nat) (ha : bad+good=total) (hb : bad<total) : 0<good := by omega

theorem singleNormCountermodel (x : Int) : (x^2-x^2)*(x-(x^2)^2)=0 := by grind

theorem crossedLeading (a b c d : Int) : (a*c+b*d)-(a*d+b*c)=(a-b)*(c-d) := by grind

theorem literalRange : 6*(6-1)<41 ∧ ¬7*(7-1)<41 := by decide

#print axioms extremeSwap
#print axioms increases
#print axioms oneHit
#print axioms extremeBlock
#print axioms favorableAssignment
#print axioms singleNormCountermodel
#print axioms crossedLeading
#print axioms literalRange
end Bgs.DenseChargeInterpolation
