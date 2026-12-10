import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local combinatorial and algebraic guards, not a formalization of the
oscillatory propagator estimates. -/
namespace Bgs.NativeSlidingContact
open scoped BigOperators

/-- Leftmost disjoint packing: each window removed by the greedy choice
starting at u is contained in the forward interval of length 2r. -/
theorem removed_window_is_covered {u v r y : ℕ}
    (huv : u ≤ v) (hv : v ≤ u+r) (hy0 : v ≤ y) (hy1 : y ≤ v+r) :
    u ≤ y ∧ y ≤ u+2*r := by omega

/-- Converting one-sided span packing and disjoint local graph rank into
the clump rank used in the high-contact tail. -/
theorem clump_rank_inflation {L r p j J : ℝ} (hr : 0 ≤ r) (hJ : 0 ≤ J)
    (hcover : L ≤ 2*r*p) (hj : p*J ≤ j) :
    L*J ≤ 2*r*j := by
  calc
    _ ≤ (2*r*p)*J := mul_le_mul_of_nonneg_right hcover hJ
    _ = (2*r)*(p*J) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left hj (by linarith)

/-- Pathwise Boolean expansion enforcing absence of all unspecified bad starts. -/
theorem exact_bad_complement {ι : Type*} (s : Finset ι) (b : ι → ℤ) :
    (∏ i ∈ s, (1-b i)) =
      ∑ t ∈ s.powerset, (-1 : ℤ)^t.card * ∏ i ∈ t, b i := by
  classical
  simpa using (Finset.prod_sub (fun _ : ι => (1:ℤ)) b s)

/-- Dropping compatibility among distinct clumps majorizes the constrained
sum by the product of all individual choices. -/
theorem compatible_clumps_bound {ι : Type*} (s : Finset ι)
    (f : Finset (Finset ι)) (hf : f ⊆ s.powerset) (w : ι → ℝ)
    (hw : ∀ i, 0 ≤ w i) :
    (∑ t ∈ f, ∏ i ∈ t, w i) ≤ ∏ i ∈ s, (1+w i) := by
  classical
  rw [Finset.prod_one_add]
  apply Finset.sum_le_sum_of_subset_of_nonneg hf
  intro t _ _
  exact Finset.prod_nonneg fun i _ => hw i

/-- A batch of r-h+1 possible left endpoints captures all contacts of
lag at most h in a single r-window. -/
theorem lag_batch {u i l r h : ℕ}
    (hh : h ≤ r) (h0 : u ≤ i) (h1 : i ≤ u+(r-h))
    (h2 : i ≤ l) (h3 : l ≤ i+h) : u ≤ i ∧ i ≤ l ∧ l ≤ u+r := by omega

#print axioms removed_window_is_covered
#print axioms clump_rank_inflation
#print axioms exact_bad_complement
#print axioms compatible_clumps_bound
#print axioms lag_batch
end Bgs.NativeSlidingContact
