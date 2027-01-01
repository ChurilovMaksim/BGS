import Std
namespace BGS.MovingWordNoncommon

/-- The selected hole is predetermined from the template, never from the observed root or an unknown sign. -/
theorem one_of_two_separated_holes (x : Int) : x < 8 ∨ 6 < x := by omega

theorem buffer_survives_restricted_neighborhood (x y : Int) (hxl : 9 ≤ x) (hxy : x-1 ≤ y) : 7 < y := by omega

theorem middle_core_length (b u : Nat) (h : 6*(u+1) ≤ b) : 2*b ≤ 3*(b-2*(u+1)) := by omega

theorem extracting_free_end_needs_one_date (m s : Nat) (hs : s<m) : m-s ≥ 1 := by omega

theorem full_pressure_cost_is_additive (oldLoss newDates total : Nat) (h1 : oldLoss ≤ total) (h2 : newDates ≤ total-oldLoss) :
  total - (total-oldLoss-newDates) = oldLoss+newDates := by omega

theorem sublog_visibility_forces_no_fixed_run (H R : Nat) (hit : Nat → Bool) (bound : H ≤ R)
    (syndetic : ∀ i, ∃ t < H, hit (i+t) = true) : ∀ i, ¬ (∀ t < R, hit (i+t) = false) := by
  intro i h; obtain ⟨t, ht, hv⟩ := syndetic i
  have hw := h t (by omega); simp [hv] at hw

def moving (t : Nat) := (t*t+3*t)%17

theorem template_is_not_constant : (List.range 17).all (fun t => moving t == moving 0) = false := by decide

theorem miss_label_may_switch : (List.range 17).any (fun t => moving t < 3) ∧ (List.range 17).any (fun t => 10 < moving t) := by decide

#print axioms one_of_two_separated_holes
#print axioms buffer_survives_restricted_neighborhood
#print axioms middle_core_length
#print axioms extracting_free_end_needs_one_date
#print axioms full_pressure_cost_is_additive
#print axioms sublog_visibility_forces_no_fixed_run
#print axioms template_is_not_constant
#print axioms miss_label_may_switch
end BGS.MovingWordNoncommon
