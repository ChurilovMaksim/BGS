import Mathlib.Analysis.InnerProductSpace.Orthonormal
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Exact Hilbert-space, optical-resolution and arithmetic kernels.
No assertion here formalizes the physical semiclassical or probabilistic inputs. -/
namespace Bgs.SignedSourceResolution

/-- Raw finite signed-frame projection: time vectors are completely arbitrary,
not orthogonal; only the chosen whitened sources are orthonormal. -/
theorem signed_joint_comb {E J I : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℂ E] (x : J → E) (s : I → E)
    (hs : Orthonormal ℂ s) (a : J → ℂ) (jj : Finset J) (ii : Finset I) :
    ∑ i ∈ ii, ‖∑ j ∈ jj, a j * inner ℂ (s i) (x j)‖ ^ 2
      ≤ ‖∑ j ∈ jj, a j • x j‖ ^ 2 := by
  simpa only [inner_sum, inner_smul_right] using
    (hs.sum_inner_products_le (s := ii) (∑ j ∈ jj, a j • x j))

/-- The factor N/R rather than N is the key conversion from the short-clock
truncated distance to a microscopic Lipschitz point statistic. -/
theorem capped_rescale (t x : ℝ) (ht : 1 ≤ t) (_hx : 0 ≤ x) :
    min 1 (t*x) ≤ t * min 1 x := by
  by_cases h : x ≤ 1
  · rw [min_eq_right h]
    exact min_le_right _ _
  · rw [min_eq_left (le_of_not_ge h), mul_one]
    exact le_trans (min_le_left _ _) ht

/-- Quadratic mass in the first half of a Dirichlet clock strip. -/
theorem sum_first_squares (n : ℕ) :
    n^3 ≤ 3 * ∑ j ∈ Finset.range n, (j+1)^2 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ]
    calc
      (n+1)^3 ≤ n^3+3*(n+1)^2 := by ring_nf; omega
      _ ≤ 3*(∑ j ∈ Finset.range n, (j+1)^2)+3*(n+1)^2 :=
        add_le_add ih le_rfl
      _ = _ := by ring

/-- Concatenation of k many measured R-blocks for any unitary-invariant
distance on powers, using only its proved subadditivity. -/
theorem concat_clock (D : ℕ → ℝ) (h₀ : D 0 = 0)
    (h : ∀ i j, D (i+j) ≤ D i + D j) (R k : ℕ) :
    D (k*R) ≤ (k:ℝ)*D R := by
  induction k with
  | zero => simp [h₀]
  | succ k ih =>
    rw [Nat.succ_mul, Nat.cast_succ, add_mul, one_mul]
    exact le_trans (h (k*R) R) (add_le_add ih le_rfl)

/-- Exact equality of finite odd-grid occupied-site count after pairing;
one unpaired seam remains in every odd dimension. -/
theorem odd_occupied_sites (k : ℕ) :
    4 * (k+1) = 2 * ((2*k+1)+1) := by omega

#print axioms signed_joint_comb
#print axioms capped_rescale
#print axioms sum_first_squares
#print axioms concat_clock
#print axioms odd_occupied_sites
end Bgs.SignedSourceResolution
