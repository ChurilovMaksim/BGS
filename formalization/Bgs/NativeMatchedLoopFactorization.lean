import Mathlib

/-! Finite pair-factorization and common phase cancellation. The
separation, geometry, primitive counting and asymptotic transfer remain
analytic hypotheses in the application. -/
set_option autoImplicit false
open scoped BigOperators
namespace Bgs.NativeMatchedLoopFactorization

theorem pair_factorization {I J R : Type*} [CommSemiring R]
    (s : Finset I) (t : Finset J) (a : I → R) (b : J → R) :
    (∑ i ∈ s, ∑ j ∈ t, a i * b j) = (∑ i ∈ s, a i) * (∑ j ∈ t, b j) := by
  rw [Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i hi
  rw [Finset.mul_sum]

theorem common_phase_cancel (a b z : ℂ) (hz : z * star z = 1) :
    (a * z) * star (b * z) = a * star b := by
  rw [star_mul]
  calc
    a * z * (star z * star b) = (a * star b) * (z * star z) := by ring
    _ = _ := by rw [hz, mul_one]

#print axioms pair_factorization
#print axioms common_phase_cancel
end Bgs.NativeMatchedLoopFactorization
