import Lean

/-! Finite scalar kernels for TRACE-2047, not a formalization of the
smooth group, the compactification, or an asymptotic quantum gap. -/
namespace Bgs.NativeClassicalTotalCharacterGapFinite

/-- Accumulated additive phase of a word in arbitrary character phases. -/
def phase : List Int → Int
  | [] => 0
  | a::r => a+phase r

def inverse : List Int → List Int
  | [] => []
  | a::r => inverse r ++ [-a]

theorem phase_append (a b : List Int) : phase (a++b)=phase a+phase b := by
  induction a with
  | nil => simp [phase]
  | cons x r ih => simp [phase,ih]; omega

theorem phase_inverse (a : List Int) : phase (inverse a) = -phase a := by
  induction a with
  | nil => simp [phase,inverse]
  | cons x r ih =>
    rw [inverse,phase_append,ih]
    simp [phase]
    omega

/-- The characters cancel on every commutator word, including varying
characters and any product of exactly inverse-represented words. -/
theorem commutator_phase (a b : List Int) :
    phase (a++b++inverse a++inverse b)=0 := by
  rw [phase_append,phase_append,phase_append,phase_inverse,phase_inverse]
  omega

/-- If each unitary word letter costs at most eps, the accumulated
triangle-inequality error costs at most its length times eps. -/
theorem loss_budget (xs : List Rat) (eps : Rat)
    (bounds : ∀ a ∈ xs, a ≤ eps) : xs.sum ≤ (xs.length:Rat)*eps := by
  induction xs with
  | nil => simp
  | cons a r ih =>
    have ha := bounds a (by simp)
    have hrest : ∀ b ∈ r, b ≤ eps := by
      intro b hb
      exact bounds b (by simp [hb])
    have hr := ih hrest
    simp only [List.sum_cons,List.length_cons]
    grind

/-- A positive angular stretch creates an open strictly new slope
interval in the preimage angular sector. -/
theorem stretch_sector (c : Rat) (h : 1 < c) :
    1 < (1+c)/2 ∧ (1+c)/2 < c := by grind

/-- Passing from the lazy average to the one input-projection loss. -/
theorem two_projection_budget (q gap : Rat) (h : (1+q)/2 ≤ 1-gap) :
    q ≤ 1-2*gap := by grind

end Bgs.NativeClassicalTotalCharacterGapFinite

#print axioms Bgs.NativeClassicalTotalCharacterGapFinite.commutator_phase
#print axioms Bgs.NativeClassicalTotalCharacterGapFinite.loss_budget
#print axioms Bgs.NativeClassicalTotalCharacterGapFinite.stretch_sector
#print axioms Bgs.NativeClassicalTotalCharacterGapFinite.two_projection_budget
