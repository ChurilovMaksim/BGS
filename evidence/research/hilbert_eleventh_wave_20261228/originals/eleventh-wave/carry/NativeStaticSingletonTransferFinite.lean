import Std

/-! Finite algebraic kernels for actual endpoint-local singleton transfers.
The Hilbert-space endpoint scattering, physical p_N, Schur gap and coherent
calendar identities are mathematical proofs, not asserted formalized. -/
namespace Bgs.NativeStaticSingletonTransferFinite

/-- Sum of squared orthogonal fiber budgets: an ℓ² contraction on each
matching endpoint fiber has the same bound after the orthogonal sum. -/
def lhs : List (Rat×Rat) → Rat
 | [] => 0
 | a::xs => a.1+lhs xs

def rhs : List (Rat×Rat) → Rat
 | [] => 0
 | a::xs => a.2+rhs xs

theorem fiber_sum_bound (p : Rat) (xs : List (Rat×Rat))
    (h : ∀ a∈xs, a.1≤p*a.2) : lhs xs≤p*rhs xs := by
  induction xs with
  | nil => simp [lhs,rhs]
  | cons a xs ih =>
    have ha := h a (by simp)
    have ht : ∀ b∈xs, b.1≤p*b.2 := by
      intro b hb
      exact h b (by simp [hb])
    have hh := ih ht
    simp only [lhs,rhs]
    grind

/-- Telescoping costs one small correction per active, not per singleton
class or its N labels. -/
theorem active_budget (d e r : Rat) (hd : d≤e) (hr : 0≤r) : r*d≤r*e :=
  Rat.mul_le_mul_of_nonneg_left hd hr

/-- A new equality joins two classes with one nonnegative marginal cap;
weighting by the other's unit probability vector costs just p. -/
def weights (p : Rat) (xs : List (Rat×Rat)) : Rat := p*rhs xs

theorem povm_unit_bound (p : Rat) (xs : List (Rat×Rat))
    (h : ∀ a∈xs, a.1≤p*a.2) (hn : rhs xs=1) : lhs xs≤p := by
  have hh := fiber_sum_bound p xs h
  rw [hn,Rat.mul_one] at hh
  exact hh

/-- Pure singleton births and deaths are disjoint at two soft dates when
all overlapping nontrivial blocks are identical. Cardinal shadow of the
three group types; no operator-norm statement is encoded here. -/
theorem soft_group_count (common dying born persistent n : Nat)
    (h : common+dying+born+persistent=n) : dying+born≤n := by omega

/-- Removing at most 2H triples touching H hard edges, followed by selecting
one of each at most three remaining conflicting length-two intervals. -/
theorem disjoint_triple_count (j h m : Int) (hcover : j≤2*h+3*m) :
  j-2*h≤3*m := by omega

/-- Gap budgeting disjoint hard edges and persistent pairs leaves only the
rank prefactor. Arithmetic kernel for the selection count. -/
theorem loss_budget (d h m : Nat) (hc : h+2*m≤d) : h+m≤d := by omega

end Bgs.NativeStaticSingletonTransferFinite
#print axioms Bgs.NativeStaticSingletonTransferFinite.fiber_sum_bound
#print axioms Bgs.NativeStaticSingletonTransferFinite.active_budget
#print axioms Bgs.NativeStaticSingletonTransferFinite.povm_unit_bound
#print axioms Bgs.NativeStaticSingletonTransferFinite.soft_group_count
#print axioms Bgs.NativeStaticSingletonTransferFinite.disjoint_triple_count
#print axioms Bgs.NativeStaticSingletonTransferFinite.loss_budget
