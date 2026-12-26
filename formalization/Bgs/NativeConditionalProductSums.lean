import Mathlib

/-! Finite product summation after conditioning the adjacent source
variables in a multiblock partner configuration. The geometric
seam factorization and periodic-weight estimates are not formalized. -/
set_option autoImplicit false
open scoped BigOperators
namespace Bgs.NativeConditionalProductSums

theorem finite_product_factorization {I B R : Type*} [Fintype I] [Fintype B] [DecidableEq I]
    [CommSemiring R] (f : I → B → R) :
    (∑ w : I → B, ∏ i, f i (w i)) = ∏ i, ∑ b, f i b := by
  classical
  rw [Finset.prod_univ_sum, Fintype.piFinset_univ]

#print axioms finite_product_factorization
end Bgs.NativeConditionalProductSums
