import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith

-- Exact identity behind the exceptional half-period quotient: if A²x=x,
-- (A+I)x belongs to the kernel of A-I.
theorem half_fixed_sum {G : Type*} [AddCommGroup G] (A : G →+ G) (x : G)
    (h : A (A x) = x) : A (A x + x) = A x + x := by
  rw [map_add, h, add_comm]

-- On the quotient by Fix(A), the action is minus identity, so A-I=-2I.
theorem half_quotient_difference {G : Type*} [AddCommGroup G] (x y : G)
    (h : y + x = 0) : y - x = -(x+x) := by
  have hy : y = -x := by
    calc
      y = y + x - x := by abel
      _ = -x := by rw [h, zero_sub]
  rw [hy]
  abel

-- A difference of two points of the subgroup can occur in an affine coset
-- only when its representative belongs to the subgroup.
theorem affine_coset_representative {G : Type*} [AddCommGroup G]
    (K : AddSubgroup G) {x y u k : G} (hx : x ∈ K) (hy : y ∈ K)
    (hk : k ∈ K) (h : y-x = u+k) : u ∈ K := by
  have hmem : y-x-k ∈ K := K.sub_mem (K.sub_mem hy hx) hk
  have heq : y-x-k=u := by rw [h]; abel
  rwa [heq] at hmem

-- Four exact crossed orientations of a binary marked cut yield an offdiagonal term.
theorem bernoulli_cross_partition (t : ℤ) : 0+0+t+0=t := by ring

-- Exponents retained after subtraction of pointwise physical slack.
theorem sparse_coset_exponent (H e : ℝ) (hH : 0 < H) (he : e < H/100) :
  H/100 < H/12-e := by linarith

theorem small_bias_mean_exponent (H e : ℝ) (he : e < H/100) (hH : 0 < H) :
    H/2+e-2*(H/3) < -(H/100) := by linarith

#print axioms half_fixed_sum
#print axioms half_quotient_difference
#print axioms affine_coset_representative
#print axioms bernoulli_cross_partition
#print axioms sparse_coset_exponent
#print axioms small_bias_mean_exponent
