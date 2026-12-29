import Lean

/-! Finite scalar loss and primitive-renewal arithmetic. The actual
quantum contraction, complex analytic Feshbach argument and Gibbs bounds
are proved in the source, not formalized by these finite lemmas. -/
namespace NativeOldCorrectedGeometricAdjacencyScalarPair

theorem soft_loss_square (p m : Nat) (hm : m ≤ p) :
    (p-m)*(p-m)+m*m ≤ p*p := by
  obtain ⟨d,hd⟩ := Nat.exists_eq_add_of_le hm
  rw [hd]
  simp only [Nat.add_sub_cancel_left, Nat.add_mul, Nat.mul_add]
  omega

theorem hard_block_loss (f g lost L : Nat)
    (hf : 3 ≤ f) (hg : g ≤ 1) (hcomp : (f-g)*(f-g) ≤ L*lost) :
    4 ≤ L*lost := by
  have hfg : 2 ≤ f-g := by omega
  have hsq := Nat.mul_le_mul hfg hfg
  omega

theorem renewal_coeff_zero (current previous excursion old : Int)
    (hcurrent : current=previous) (hrec : current=previous+old+excursion)
    (hold : old=0) : excursion=0 := by omega

theorem primitive_pair_shift_bound (d r : Nat) (hd : 2*d≤r) :
    d+d≤r := by omega

theorem aligned_sum_cost (xs : List Nat) (cost : Nat)
    (h : ∀ x ∈ xs, x ≤ cost) : xs.sum ≤ xs.length*cost := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx := h x (List.Mem.head _)
    have hxs : ∀ y ∈ xs, y ≤ cost := by
      intro y hy
      exact h y (List.Mem.tail x hy)
    have ht := ih hxs
    simp only [List.sum_cons, List.length_cons, Nat.succ_mul]
    omega

end NativeOldCorrectedGeometricAdjacencyScalarPair
