import Std
namespace BGS.HardDwellRecord

/-- Exact anchored subset expansion; the two branches retain or difference the next actual label. -/
def sparseExpand : List Nat → (List Nat → Int) → Int
  | [], h => h []
  | a :: xs, h =>
    sparseExpand xs h + sparseExpand xs (fun s => h (a :: s) - h s)

theorem sparse_mobius_exact (xs : List Nat) (h : List Nat → Int) :
    sparseExpand xs h = h xs := by
  induction xs generalizing h with
  | nil => rfl
  | cons a xs ih => simp only [sparseExpand, ih]; omega

/-- Boolean difference cannot create a response below the additively charged tail threshold. -/
theorem difference_below_tail (T d ell : Nat) (f : Nat → Int)
    (ht : ∀ t < T, f t = 0) (h : d+ell<T) : f (d+ell) - f d = 0 := by
  rw [ht _ h, ht _ (by omega)]; decide

theorem dwell_lower_by_record_order (u : Nat) (ls : List Nat)
    (h : ∀ x ∈ ls, u ≤ x) : ls.length * u ≤ ls.sum := by
  induction ls with
  | nil => simp
  | cons a xs ih =>
    have ha := h a (by simp)
    have hh := ih (fun x hx => h x (by simp [hx]))
    simp only [List.length_cons, Nat.add_mul, Nat.one_mul, List.sum_cons]
    omega

theorem pays_free_end (m covered : Nat) (h : covered < m) : 1 ≤ m-covered := by omega

def onesRun (w : List Bool) (start len : Nat) : Bool :=
  (List.range len).all fun t => w[(start+t)%w.length]!
def maximalAt (w : List Bool) (i l : Nat) : Bool :=
  (0 < l && l < w.length) && onesRun w i l &&
  !(w[(i+w.length-1)%w.length]!) && !(w[(i+l)%w.length]!)

theorem exact_wrap_run_and_single_free_date :
    maximalAt [true,true,false,true,true,true] 3 5 = true := by decide
theorem not_a_proper_subinterval :
    maximalAt [true,true,false,true,true,true] 3 4 = false := by decide
theorem all_one_word_has_no_proper_maximal_record :
    maximalAt [true,true,true,true] 0 3 = false := by decide
theorem can_have_two_separate_long_runs :
    (maximalAt [true,true,false,true,true,false] 0 2 &&
     maximalAt [true,true,false,true,true,false] 3 2) = true := by decide
theorem no_double_debit_for_overlapping_named_windows :
    (maximalAt [true,true,true,true,false] 0 3 &&
     maximalAt [true,true,true,true,false] 1 3) = false := by decide
theorem buffer_exclusion (sep eps d : Nat) (hb : 2*eps < sep)
    (hx : sep ≤ d) : eps < d := by omega

#print axioms sparse_mobius_exact
#print axioms difference_below_tail
#print axioms dwell_lower_by_record_order
#print axioms pays_free_end
#print axioms exact_wrap_run_and_single_free_date
#print axioms not_a_proper_subinterval
#print axioms all_one_word_has_no_proper_maximal_record
#print axioms can_have_two_separate_long_runs
#print axioms no_double_debit_for_overlapping_named_windows
#print axioms buffer_exclusion
end BGS.HardDwellRecord
