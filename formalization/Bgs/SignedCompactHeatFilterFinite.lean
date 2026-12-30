import Lean

/-! Finite algebraic guards for the signed compact microscopic heat filter.
No formalization of the analytic approximation, signed measures or asymptotic TV bound. -/
namespace Bgs.SignedCompactHeatFilter

theorem lower_block_count (N m lo : Int) (h : m-lo < N-1) :
    0 < lo-m+N-1 := by omega

theorem lower_block_neighbor (N m lo n : Int)
    (hm : N < m) (hlo : lo ≤ m) (h1 : m-N+1 ≤ n) (h2 : n < lo) :
    1 ≤ n ∧ 1 ≤ m-n ∧ m-n < N ∧ N+1 ≤ m+n := by omega

theorem polynomial_support (n0 L k j : Int)
    (hk : 0 ≤ k ∧ k < L) (hj : 0 ≤ j ∧ j ≤ k) :
    n0 ≤ n0+j ∧ n0+j < n0+L := by omega

theorem full_neighbor_count (N m : Int) (_h : 2 ≤ N) :
    (m-1-(m-N+1)+1) + (m+N-1-(m+1)+1) = 2*N-2 := by omega

theorem exterior_count (N inside : Int) :
    (2*N-2)-(inside-1)=2*N-1-inside := by omega

theorem grid_last_time_cleared (B L j : Int) (hB : 0 ≤ B)
    (hj : 0 ≤ j ∧ j ≤ L) : 0 ≤ B*j ∧ B*j ≤ B*L := by
  constructor
  · exact Int.mul_nonneg hB hj.1
  · exact Int.mul_le_mul_of_nonneg_left hj.2 hB

theorem split_tail (n s t : Int) :
    n*(s+t)-n*s=n*t := by grind

theorem signed_filter_factor_zero (x r p : Int) (h : x=r) : (x-r)*p=0 := by
  subst x
  simp

theorem mass_product (r p : Int) : p-r*p=(1-r)*p := by grind

theorem total_variation_product_fn (r a b : Nat) :
    (a+b)+r*(a+b) = (a+r*b)+(b+r*a) := by grind

theorem integral_annihilation (mass q residual : Int) (h : mass=q+residual)
    (hq : q=0) : mass=residual := by omega

#print axioms lower_block_count
#print axioms lower_block_neighbor
#print axioms polynomial_support
#print axioms full_neighbor_count
#print axioms exterior_count
#print axioms grid_last_time_cleared
#print axioms split_tail
#print axioms signed_filter_factor_zero
#print axioms mass_product
#print axioms total_variation_product_fn
#print axioms integral_annihilation
end Bgs.SignedCompactHeatFilter
