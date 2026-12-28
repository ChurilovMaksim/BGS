import Mathlib

/-! General algebraic ingredients of TRACE370, independent of the kicked cat.
These prove the finite Fourier-orbit Green--Kubo factorization, the signed
eigen-coordinate invariant, cumulative-sum reconstruction, and the exact
Euclidean leading-tail expansion. They do not establish absolute convergence,
lattice orbit counting, or the critical Sobolev limit. -/
set_option autoImplicit false
namespace Bgs.Trace370OrbitEnergy

open scoped BigOperators

/-- Every finite truncation of one oriented orbit has pair correlation
equal to the complex squared modulus of its total coefficient. -/
theorem finite_orbit_energy {ι : Type*} (s : Finset ι) (c : ι → ℂ) :
    (∑ i ∈ s, ∑ j ∈ s, c i * (star (c j))) =
      (∑ i ∈ s, c i) * star (∑ j ∈ s, c j) := by
  rw [map_sum (starRingEnd ℂ)]
  rw [Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i hi
  rw [Finset.mul_sum]

/-- The product of signed dual eigen-coordinates is invariant.
Negative expanding eigenvalues are allowed. -/
theorem invariant_product (a u v : ℝ) (ha : a ≠ 0) :
    (a * u) * (a⁻¹ * v) = u * v := by
  calc
    (a * u) * (a⁻¹ * v) = (a * a⁻¹) * (u * v) := by ring
    _ = u * v := by simp [ha]

/-- The exact prefix reconstruction of a finite coboundary. -/
theorem prefix_difference (c : ℕ → ℂ) (n : ℕ) :
    (∑ k ∈ Finset.range (n+1), c k) -
      (∑ k ∈ Finset.range n, c k) = c n := by
  rw [Finset.sum_range_succ]
  ring

/-- Coefficients of the edge response split into two tails, with exactly
the early-inclusive / late-exclusive cumulative coefficient signs. -/
theorem edge_split (su un prefix suffix : ℂ) :
    su * prefix - un * suffix =
      su * (prefix + suffix) - (su + un) * suffix := by ring

theorem edge_split_negative (su un prefix suffix : ℂ) :
    su * prefix - un * suffix =
      -un * (prefix + suffix) + (su + un) * prefix := by ring

/-- The critical weighted tail is constant plus two powers of the inverse
expansion scale, expressed using scalar Gram entries U,V,W. This is an
exact identity, not an asymptotic estimate. Set t=a⁻¹ᵖʳ for r≥0,
where A,B are the two initial coordinate components and t≠0. -/
theorem weighted_tail_expansion (t A B U V W : ℝ) (ht : t ≠ 0) :
    ((A / t)^2 * U + 2*(A / t)*(B*t)*V + (B*t)^2*W) * (B*t)^2 =
      A^2*B^2*U + 2*A*B^3*V*t^2 + B^4*W*t^4 := by
  field_simp
  <;> ring

#print axioms finite_orbit_energy
#print axioms invariant_product
#print axioms prefix_difference
#print axioms edge_split
#print axioms edge_split_negative
#print axioms weighted_tail_expansion
end Bgs.Trace370OrbitEnergy
