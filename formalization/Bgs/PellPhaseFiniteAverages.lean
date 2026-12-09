import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.Card

/-!
# Exact mean of a lifted periodic winding difference

This is only the finite-translation identity used in the Pell phase example.
It does not identify a real source, a stationary phase, or any oscillatory sum.
-/

open scoped BigOperators

namespace Bgs.PellPhaseFiniteAverages

variable {G A : Type*} [Fintype G] [AddGroup G] [AddCommGroup A]

/-- Every translation of a finite group leaves an additive sum unchanged. -/
theorem sum_translate (D : G → A) (v : G) :
    (∑ q : G, D (q + v)) = ∑ q : G, D q := by
  let e : G ≃ G :=
    { toFun := fun q => q + v
      invFun := fun q => q - v
      left_inv := fun q => add_sub_cancel_right q v
      right_inv := fun q => sub_add_cancel q v }
  exact Equiv.sum_comp e D

/-- Average the mixed difference over the second-source clock on a cyclic row.
The two rows can have entirely unrelated correction functions. -/
theorem sum_mixed_difference_rows (D E : G → A) (v : G) :
    (∑ q : G, ((E (q + v) - E q) - (D (q + v) - D q))) = 0 := by
  simp only [Finset.sum_sub_distrib, sum_translate, sub_self]

/-- Adding a constant bare term gives exactly cardinality times that term. -/
theorem sum_bare_plus_mixed_difference (D E : G → A) (v : G) (bare : A) :
    (∑ q : G, (bare + ((E (q + v) - E q) - (D (q + v) - D q)))) =
      (Fintype.card G) • bare := by
  rw [Finset.sum_add_distrib, sum_mixed_difference_rows, add_zero]
  simp

end Bgs.PellPhaseFiniteAverages
