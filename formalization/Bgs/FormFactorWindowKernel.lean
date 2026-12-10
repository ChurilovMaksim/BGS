import Mathlib.LinearAlgebra.Vandermonde
import Mathlib.Algebra.Order.Ring.Unbundled.Basic
import Mathlib.Data.Nat.Prime.Defs

/-! Exact linear and integer pieces of the universal nonescaping spectral
window argument. The algebraic geometry/properness is not encoded here. -/

namespace Bgs.FormFactorWindowKernel

open Finset
open scoped BigOperators

/-- A nonzero grouped weight cannot disappear on any sufficiently long
consecutive positive-power block. Valid over an arbitrary integral domain. -/
theorem shifted_vandermonde {R : Type*} [CommRing R] [IsDomain R] {d L : ℕ}
    (z w : Fin d → R) (M : ℕ) (hinj : Function.Injective z) (hnz : ∀ i, z i ≠ 0)
    (hlen : d ≤ L) (quiet : ∀ j : Fin L, ∑ i, w i * z i^(M+(j:ℕ)) = 0) : w = 0 := by
  have hh : (fun i ↦ w i * z i^M) = 0 :=
    Matrix.eq_zero_of_forall_pow_sum_mul_pow_eq_zero hinj (by
      intro j
      simpa only [pow_add, mul_assoc] using quiet ⟨j, Nat.lt_of_lt_of_le j.isLt hlen⟩)
  funext i
  have hi : w i * z i^M = 0 := congrFun hh i
  exact (mul_eq_zero.mp hi).resolve_right (pow_ne_zero _ (hnz i))

/-- The two nonempty extreme-support groups have room for at most
floor(N^2/4) ordered products if their supports are disjoint. -/
theorem extreme_count (a b N : ℕ) (h : a+b ≤ N) : a*b ≤ N^2/4 := by
  apply (Nat.le_div_iff_mul_le (by decide : 0 < 4)).mpr
  calc
    _ = 4*a*b := by ac_rfl
    _ ≤ (a+b)^2 := four_mul_le_sq_add a b
    _ ≤ _ := Nat.pow_le_pow_left h 2

/-- In characteristic at least N, not all grouped multiplicities can
vanish: the total multiplicity a*b is nonzero modulo p. -/
theorem prime_not_dvd_total (a b N p : ℕ) (hp : p.Prime) (ha : 0 < a) (hb : 0 < b)
    (h : a+b ≤ N) (hchar : N ≤ p) : ¬ p ∣ a*b := by
  intro hd
  rcases hp.dvd_mul.mp hd with hpa | hpb
  · have := Nat.le_of_dvd ha hpa
    omega
  · have := Nat.le_of_dvd hb hpb
    omega

/-- The mixed-radix construction underlying sharpness needs no
coprimality. Reflect the second digit and translate the residue to get
the differences b*i-j used by the two phase clusters. -/
theorem mixed_radix (a b : ℕ) (hb : 0 < b) (k : ℕ) (hk : k < a*b) :
    ∃ i < a, ∃ j < b, i*b + j = k := by
  refine ⟨k/b, (Nat.div_lt_iff_lt_mul hb).mpr hk, k%b, Nat.mod_lt k hb, ?_⟩
  rw [Nat.mul_comm]
  exact Nat.div_add_mod k b

#print axioms shifted_vandermonde
#print axioms extreme_count
#print axioms prime_not_dvd_total
#print axioms mixed_radix

end Bgs.FormFactorWindowKernel
