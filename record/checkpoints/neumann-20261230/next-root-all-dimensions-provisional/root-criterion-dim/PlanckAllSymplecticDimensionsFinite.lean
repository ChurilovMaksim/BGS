import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic
/- Bounded exact scaling and rank-compression kernels. No asymptotic
   metaplectic, Egorov, or infinite-dimensional spectral theorem is claimed formalized. -/
namespace Bgs.PlanckAllSymplecticDimensionsFinite
open BigOperators
theorem phase_space_dimension (N d : ℕ) : N^(2*d)=(N^d)^2 := by
  rw [Nat.mul_comm 2 d,pow_mul]
theorem gaussian_mass_product (D : ℚ) (d : ℕ) : (D/2)^d=D^d/(2:ℚ)^d := by
  rw [div_pow]
theorem rank_compression_positive (c r : ℚ) (hr : 0 ≤ r) (h : 2 ≤ c*r) :
  c*r*r-r ≥ c*r*r/2 := by
  have hh : 0 ≤ r*(c*r/2-1) := mul_nonneg hr (by linarith)
  nlinarith
theorem rank_compression_scale (c r D : ℚ) (hD : 0<D) (hr : 0 ≤ r) (h : 2 ≤ c*r) :
  c*r*r/D-r/D ≥ c*r*r/(2*D) := by
  have hh := rank_compression_positive c r hr h
  have h1 := div_le_div_of_nonneg_right hh (le_of_lt hD)
  calc
    c*r*r/(2*D) = c*r*r/2/D := by ring
    _ ≤ (c*r*r-r)/D := h1
    _ = c*r*r/D-r/D := by ring
theorem purity_dimension_cancellation (D C S : ℚ) (hD : D ≠ 0) :
  D*(C*S/D)=C*S := by field_simp
theorem planck_mesh_factor (N : ℚ) (d : ℕ) (hN : N ≠ 0) :
  N^d * (N^d)⁻¹ = 1 := by
  exact mul_inv_cancel₀ (pow_ne_zero _ hN)
theorem finite_shifted_gaussian_sum {ι : Type*} [Fintype ι]
 (w : ι → ℚ) (u : ι → ℚ) (a : ℚ) :
 (∑ i : ι, a*w i*u i)=a*(∑ i : ι, w i*u i) := by
 rw [Finset.mul_sum]
 apply Finset.sum_congr rfl
 intro i hi
 ring
theorem crossed_pair_product (a : ℚ) (d : ℕ) : (a⁻¹)^d=(a^d)⁻¹ := by
 rw [inv_pow]
theorem hessian_nonzero_factor_upper (a b k : ℚ) (hb : 0 ≤ b) :
 (1+k*k*a*a/4) ≤ (1+k*k*a*a/4)*(1+b) := by
 have hp : 0 ≤ 1+k*k*a*a/4 := by
   nlinarith [sq_nonneg (k*a)]
 have hq := mul_nonneg hp hb
 nlinarith
theorem two_dimensional_determinant_normalization (a b c d t : ℚ) :
 (t*a)*(t*d)-(t*b)*(t*c)=t^2*(a*d-b*c) := by ring
#print axioms phase_space_dimension
#print axioms gaussian_mass_product
#print axioms rank_compression_positive
#print axioms rank_compression_scale
#print axioms purity_dimension_cancellation
#print axioms planck_mesh_factor
#print axioms finite_shifted_gaussian_sum
#print axioms crossed_pair_product
#print axioms hessian_nonzero_factor_upper
#print axioms two_dimensional_determinant_normalization
end Bgs.PlanckAllSymplecticDimensionsFinite
