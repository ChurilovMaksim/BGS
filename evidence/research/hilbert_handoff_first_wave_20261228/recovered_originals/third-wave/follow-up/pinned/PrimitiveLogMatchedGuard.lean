import Std
/-! Finite combinatorial and arithmetic kernels for the W6 primitive-log
reduction. This is not a formalization of native W6, pressure, analytic
logarithms, Gibbs/Hellinger or BGS. -/
namespace Bgs.PrimitiveLogMatchedGuard

def total : List Nat → Nat
 | [] => 0
 | a::xs => a+total xs

def squares : List Nat → Nat
 | [] => 0
 | a::xs => a*a+squares xs

/-- Ordered positive and negative primitive pairs: repeated labels count
once; distinct unordered pairs contribute four assignments. -/
def matched : List Nat → Nat
 | [] => 0
 | a::xs => a*a+4*a*total xs+matched xs

theorem matched_fourth (xs : List Nat) :
    matched xs+squares xs = 2*total xs*total xs := by
  induction xs with
  | nil => decide
  | cons a xs ih =>
    simp only [matched,squares,total]
    simp only [Nat.mul_add, Nat.add_mul]
    have h₁ : 2*a*total xs = 2*(a*total xs) := by rw [Nat.mul_assoc]
    have h₂ : 2*total xs*a = 2*(a*total xs) := by rw [Nat.mul_assoc, Nat.mul_comm (total xs) a]
    rw [h₁,h₂]
    simp only [Nat.mul_assoc] at *
    omega

/-- Index of the proper-divisor repeat exponent is nonnegative. -/
theorem repeat_exponent (m d : Nat) (h : 2*d ≤ m) :
    2*d+(m-2*d)=m := by omega

/-- Proper-period square exponent is at least the full elapsed period. -/
theorem repeat_square_exponent (m d : Nat) (h : 2*d ≤ m) :
    m ≤ 2*(m-d) := by omega

/-- Finite pairing test for the three exact sample squared amplitudes. -/
theorem marker_sample : matched [5,5,10] = 2*20*20-(25+25+100) := by decide

end Bgs.PrimitiveLogMatchedGuard
#print axioms Bgs.PrimitiveLogMatchedGuard.matched_fourth
#print axioms Bgs.PrimitiveLogMatchedGuard.repeat_exponent
#print axioms Bgs.PrimitiveLogMatchedGuard.repeat_square_exponent
#print axioms Bgs.PrimitiveLogMatchedGuard.marker_sample
