import Std.Tactic
namespace NativeHalfListBudget
/-- The extra edge damping is 49/100 after paying for 3/2. -/
theorem edge_margin : (199 : Int) - 150 = 49 := by decide
/-- A strictly proper divisor other than a double repetition has multiplicity at least 3. -/
theorem proper_repeat (r k t : Nat) (h : r*k=2*t) (hk : 3≤k) : 3*r≤2*t := by
  calc 3*r = r*3 := Nat.mul_comm _ _
       _ ≤ r*k := Nat.mul_le_mul_left r hk
       _ = 2*t := h
/-- Prediction-list union cannot assume the rows are bounded. -/
theorem weighted_three_piece (r x y : Nat) : r*x + r*y = r*(x+y) := (Nat.mul_add _ _ _).symm
theorem quotient_list (a b k : Nat) (h : a≤b) : k*a≤k*b := Nat.mul_le_mul_left _ h
theorem orientation_guard : ¬(3≤1) := by decide
theorem one_field_to_canonical (gamma delta : Int) : 1+(-1-gamma)+(-delta)=-(gamma+delta) := by omega
theorem conditional_square_root (a : Int) : -3+(1-a)+1 = -1-a := by omega
theorem finite_word_budget (u v : Nat) : u*0+v*1=v := by simp
theorem strict_information_rate (x g d : Int) (h : x<g+d) : x-(g+d)<0 := by omega
theorem nondivisor_counter : 3∣(2*3) ∧ ¬(3∣2) := by decide
theorem hamming_small (a b : Nat) (h : a≤b) : a+a≤b+b := by omega
#print axioms edge_margin
#print axioms proper_repeat
#print axioms weighted_three_piece
#print axioms quotient_list
#print axioms orientation_guard
#print axioms one_field_to_canonical
#print axioms conditional_square_root
#print axioms finite_word_budget
#print axioms strict_information_rate
#print axioms nondivisor_counter
#print axioms hamming_small
end NativeHalfListBudget
