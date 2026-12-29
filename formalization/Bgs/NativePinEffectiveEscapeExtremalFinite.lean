import Lean

/-! Finite reflection, circle spacing, and denominator/exponent bookkeeping. In particular these kernels do not formalize Roy's transcendence theorem or literal BGS. -/
namespace Bgs.NativePinEffectiveEscapeExtremalFinite

theorem singleReflection (n l m : Nat) (hl : 8*l<n) (hm : 4*m≤7*n) :
  m<2*(n-l) := by omega

theorem offDiagonalRadius (m n l : Nat) (hm : n≤m) (hl : l≤n) :
  (m-(n-l))-l=m-n := by omega

theorem firstCoefficientBeforeReflection (l n j : Nat) (hl : 2*l<n) (hj : j≤l) :
  j<n-l := by omega

theorem newtonFirstTwo (p q : Rat) :
  -2*((p*p-q)/2)-(-p)*p=q := by grind

theorem reciprocalFormalAngular (x y : Rat) : (x-y)+y=x := by grind

theorem reflectedSignTwice (p s : Rat) (h : s*s=1) : s*(s*p)=p := by grind

theorem normClearingFactor (a b k : Rat) : (k*a)*(k*b)=k^2*(a*b) := by grind

theorem unitClockWidth (n d : Nat) (hd : 8*d≤n) : 8*(7*n*d)≤7*n*n := by
  have h := Nat.mul_le_mul_left (7*n) hd
  simpa [Nat.mul_assoc,Nat.mul_comm,Nat.mul_left_comm] using h

theorem integerWeightSample (n m : Int) : (n-2*(2*m-3*n))^2 = (7*n-4*m)^2 := by grind

theorem floorFortyOne : 17*41^5≤2^41 ∧ (41:Nat)*(41-1)≥4*41 := by decide

end Bgs.NativePinEffectiveEscapeExtremalFinite
