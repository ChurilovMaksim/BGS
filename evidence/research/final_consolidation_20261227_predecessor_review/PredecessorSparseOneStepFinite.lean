import Std

/-! Independent finite integer arithmetic kernels for TRACE1587/1607.
These statements do not formalize any DPP limit, physical singular-vector
space, tridiagonal simplicity, or native asymptotic. -/
namespace PredecessorSparseOneStepFinite

/-- Exact partition of observation centers into fully refreshed, two edge
    shells, and untouched positions on a finite cyclic grid. -/
theorem sparse_partition_counts (M B k : Nat) (hk : 1 ≤ k)
    (hB : k ≤ B) (hM : B + k - 1 ≤ M) :
    (B-k+1) + 2*(k-1) + (M-(B+k-1)) = M := by omega

/-- The factor 1+cos(2πk/N) cannot vanish at an odd period. -/
theorem odd_period_no_half (N k : Nat) (hN : N % 2 = 1) : 2*k ≠ N := by omega

/-- Direct finite multiplication at the first literal odd tower level. -/
theorem first_tower_link (k : Fin 41) : (7*k.val) % 41 = 0 → k.val = 0 := by
  have hk := k.isLt
  omega

/-- Exact coordinate support after the integral inverse cat. -/
theorem inverse_cat_box (x y L : Int)
    (hx : -9*L ≤ x ∧ x ≤ 9*L) (hy : -9*L ≤ y ∧ y ≤ 9*L) :
    -63*L ≤ 3*x-2*y ∧ 3*x-2*y ≤ 63*L ∧
    -63*L ≤ -4*x+3*y ∧ -4*x+3*y ≤ 63*L := by omega

/-- Squared rational margin ensuring 63(1+1/√2)<120. -/
theorem adapted_box_margin : (63 : Nat)^2 < 2*(57 : Nat)^2 := by decide

/-- Arithmetic dimension threshold, given the low-isotypic dimension bound. -/
theorem quotient_dimension_floor (dim low N : Nat)
    (h : low ≤ 2+6*(N-1)) :
    dim-(2+6*(N-1)) ≤ dim-low := by omega

#print axioms sparse_partition_counts
#print axioms odd_period_no_half
#print axioms first_tower_link
#print axioms inverse_cat_box
#print axioms adapted_box_margin
#print axioms quotient_dimension_floor
end PredecessorSparseOneStepFinite
