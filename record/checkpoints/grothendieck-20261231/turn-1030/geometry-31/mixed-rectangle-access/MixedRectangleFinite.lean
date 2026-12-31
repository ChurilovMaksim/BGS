import Lean

theorem affine_rectangle_phase_cancel (z w y : Int) : -w*y+(z+w)*y-z*y = 0 := by
  rw [Int.add_mul, Int.neg_mul]
  omega

theorem translated_stable_phase (z w y : Int) : (z+w)*y-z*y=w*y := by
  rw [Int.add_mul]
  omega

theorem translated_unstable_phase (z w y : Int) : -w*y+(z+w)*y=z*y := by
  rw [Int.add_mul, Int.neg_mul]
  omega

theorem sides_from_decks (sz uz sw uw z w : Int)
    (hz : z=sz-uz) (hw : w=sw-uw) :
    sz+uw+w=sz+sw ∧ sz-z+uw=uz+uw := by omega

theorem mixed_side_negation (a b z w : Int) (ha : a=z) (hb : b=w) : -a=-z ∧ -b=-w := by omega

#print axioms affine_rectangle_phase_cancel
#print axioms translated_stable_phase
#print axioms translated_unstable_phase
#print axioms sides_from_decks
#print axioms mixed_side_negation
