import Lean

/-! Finite extremal-assignment, confluent leading coefficient, and jet countercontrols for the exponential minor argument. -/
namespace Bgs.NativePhysicalHermiteFinite

theorem inversionImprovement (a b x y : Int) :
  a*x+b*y-(a*y+b*x)=(b-a)*(y-x) := by grind

theorem equalNodeVandermonde (x y : Int) : 1*y-1*x=y-x := by omega

theorem orderedStrictTwo (a b x y : Nat) (hab : a<b) (hxy : x<y) :
  a*y+b*x < a*x+b*y := by
  have h₁ : 0 < (b: Int)-(a:Int) := by omega
  have h₂ : 0 < (y: Int)-(x:Int) := by omega
  have h₃ := Int.mul_pos h₁ h₂
  have h := inversionImprovement (a:Int) (b:Int) (x:Int) (y:Int)
  omega

theorem confluentThree (a b c : Rat) :
  b*c^2-c*b^2-a*c^2+c*a^2+a*b^2-b*a^2=(b-a)*(c-a)*(c-b) := by grind

theorem twoValuedEvenCounter (x y : Rat) : 1*(x+y)-1*(y+x)=0 := by grind

theorem positiveNodesUniqueTop (t u a b : Nat) (ht : 0<t) (hab : a<b) :
  t*a+u < t*b+u := by exact Nat.add_lt_add_right (Nat.mul_lt_mul_of_pos_left hab ht) u

end Bgs.NativePhysicalHermiteFinite
