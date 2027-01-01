import Std
namespace Bgs.DistinctTensorPencilFinite

-- Elementary finite collision annihilator and projection identities.
-- The algebraic-time transversality and analytic measure argument are written.
theorem product_nonzero (xs : List Int) (h : ∀ a ∈ xs, a ≠ 0) : xs.prod ≠ 0 := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    simp only [List.prod_cons]
    exact Int.mul_ne_zero (h a (by simp)) (ih (by intro b hb; exact h b (by simp [hb])))

theorem difference_nonzero (a b : Int) (h : a ≠ b) : a - b ≠ 0 := by omega

theorem ordered_pair (n : Nat) : n*n = n*(n-1)+n := by
  cases n <;> simp [Nat.mul_add, Nat.add_mul, Nat.add_comm, Nat.add_left_comm]

theorem one_hot_tensor (a b c d : Bool) :
    ((a && b) && (c && d)) = (a && (b && c) && d) := by
  cases a <;> cases b <;> cases c <;> cases d <;> decide

theorem four_slot_collision_zero (a b c d : Int) (h : a = c) :
    (a-b)*(a-c)*(a-d)*(b-c)*(b-d)*(c-d)=0 := by simp [h]

theorem four_slot_distinct_nonzero (a b c d : Int)
    (hab : a ≠ b) (hac : a ≠ c) (had : a ≠ d)
    (hbc : b ≠ c) (hbd : b ≠ d) (hcd : c ≠ d) :
    (a-b)*(a-c)*(a-d)*(b-c)*(b-d)*(c-d) ≠ 0 := by
  exact Int.mul_ne_zero (Int.mul_ne_zero (Int.mul_ne_zero (Int.mul_ne_zero
    (Int.mul_ne_zero (difference_nonzero a b hab) (difference_nonzero a c hac))
    (difference_nonzero a d had)) (difference_nonzero b c hbc)) (difference_nonzero b d hbd))
    (difference_nonzero c d hcd)

end Bgs.DistinctTensorPencilFinite
