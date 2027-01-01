import Std
namespace BGS.RelativeContactPulse

def condExpand : List (Nat × Nat) → (List (Nat × Nat) → Int) → Int
  | [], h => h []
  | a :: xs, h => condExpand xs h + condExpand xs (fun v => h (a :: v) - h v)
theorem categorical_mobius (xs : List (Nat × Nat)) (h : List (Nat × Nat) → Int) :
    condExpand xs h = h xs := by
  induction xs generalizing h with
  | nil => rfl
  | cons a xs ih => simp only [condExpand, ih]; omega

def forward (w : Int × Int) : Int × Int := (3*w.1+4*w.2,2*w.1+3*w.2)
def backward (w : Int × Int) : Int × Int := (3*w.1-4*w.2,-2*w.1+3*w.2)
def char (k w : Int × Int) := k.1*w.1+k.2*w.2
def dualDiff (k : Int × Int) : Int × Int := (2*k.1+2*k.2, 4*k.1+2*k.2)
theorem reverse_clean_step (q p : Int) : backward (forward (q,p)) = (q,p) := by
  simp only [forward,backward,Prod.mk.injEq]; constructor <;> omega
/-- Fixed native examples check transpose (not forward) on the opposite pair. -/
theorem actual_opposite_graph_pin :
    char (5,-3) (forward (123,-17))-char (5,-3) (123,-17)
     = char (dualDiff (5,-3)) (123,-17) := by decide
theorem more_than_one_realization_is_not_unweighted_union :
    (([0,0,1,1,1,2]:List Nat).count 1)=3 := by decide
theorem fixed_output_row_mean_can_hide_an_exception :
    (([0,0,0,64,0,0,0,0]:List Nat).sum)/8=8 := by decide
theorem do_not_replace_signed_mean_by_average_modulus :
    (([-1,1,-1,1]:List Int).sum=0) ∧ (([-1,1,-1,1]:List Int).map Int.natAbs).sum=4 := by decide
theorem presence_implies_two_nonnegative_terms (k : Nat) (h : 2 ≤ k) :
    1+k ≤ 2*(k+(k-2)) := by omega
theorem G1_four_half_grid (p : Fin 2 × Fin 2) :
    (2*p.1.val)%2=0 ∧ (2*p.2.val)%2=0 := by omega
#print axioms categorical_mobius
#print axioms reverse_clean_step
#print axioms actual_opposite_graph_pin
#print axioms more_than_one_realization_is_not_unweighted_union
#print axioms fixed_output_row_mean_can_hide_an_exception
#print axioms do_not_replace_signed_mean_by_average_modulus
#print axioms presence_implies_two_nonnegative_terms
#print axioms G1_four_half_grid
end BGS.RelativeContactPulse
