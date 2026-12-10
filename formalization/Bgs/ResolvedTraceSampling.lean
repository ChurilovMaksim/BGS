import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
/-! General algebraic ingredients for the return-mesh argument, not a
formalization of the analytic Sobolev embedding or Fourier moment limit. -/
namespace Bgs.ResolvedTraceSampling

/-- Rational-mesh samples in a unit bin cannot cover a longer within-residue
index span. In the application P/rQ is the sampling increment before
decomposing times by their mod-r residue. -/
theorem bin_span {p q off L j k : Nat} (hjk : j ≤ k)
    (low : L ≤ p*j+off) (high : p*k+off < L+q) : p*(k-j) < q := by
  have hh : p*(k-j)+p*j=p*k := by rw [← Nat.mul_add, Nat.sub_add_cancel hjk]
  omega

/-- Signed amplitude errors imply pointwise errors in the squared modulus. -/
theorem energy_of_amplitude (z w : ℂ) :
    |‖z‖^2-‖w‖^2| ≤ ‖z-w‖^2 + 2*‖w‖*‖z-w‖ := by
  have ha : |‖z‖-‖w‖| ≤ ‖z-w‖ := by
    simpa [dist_eq_norm] using (abs_dist_sub_le z w 0)
  have hz : ‖z‖ ≤ ‖z-w‖+‖w‖ := by
    simpa using (norm_add_le (z-w) w)
  calc
    |‖z‖^2-‖w‖^2| = |‖z‖-‖w‖| * (‖z‖+‖w‖) := by
      rw [sq_sub_sq, abs_mul, abs_of_nonneg (add_nonneg (norm_nonneg z) (norm_nonneg w))]
      ring
    _ ≤ ‖z-w‖*(‖z‖+‖w‖) := mul_le_mul_of_nonneg_right ha (by positivity)
    _ ≤ ‖z-w‖*((‖z-w‖+‖w‖)+‖w‖) := mul_le_mul_of_nonneg_left (add_le_add hz (le_refl ‖w‖)) (by positivity)
    _ = ‖z-w‖^2 + 2*‖w‖*‖z-w‖ := by ring

/-- Nonnegative finite weighting of the pointwise amplitude-to-energy step. -/
theorem finite_weighted_energy {ι : Type*} (S : Finset ι) (u v : ι → ℂ)
    (h : ι → ℝ) (hh : ∀ i ∈ S, 0 ≤ h i) :
    ∑ i ∈ S, h i * |‖u i‖^2-‖v i‖^2| ≤
      ∑ i ∈ S, h i * (‖u i-v i‖^2 + 2*‖v i‖*‖u i-v i‖) := by
  exact Finset.sum_le_sum (fun i hi => mul_le_mul_of_nonneg_left (energy_of_amplitude _ _) (hh i hi))

/-- The finite sample-sum bound behind the Sobolev/Parseval argument after
grouping unit-bin sample times by their discrete Fourier residue. -/
theorem sum_of_fibres {ι α : Type*} (q : Finset ι) (D : ι → Finset α)
    (X : ι → α → ℝ) (B : ι → ℝ) (M : ℕ)
    (counts : ∀ i ∈ q, (D i).card ≤ M)
    (hB : ∀ i ∈ q, 0 ≤ B i)
    (upper : ∀ i ∈ q, ∀ j ∈ D i, X i j ≤ B i) :
    ∑ i ∈ q, ∑ j ∈ D i, X i j ≤ (M:ℝ) * ∑ i ∈ q, B i := by
  calc
    ∑ i ∈ q, ∑ j ∈ D i, X i j ≤ ∑ i ∈ q, ∑ _j ∈ D i, B i := by
      exact Finset.sum_le_sum (fun i hi => Finset.sum_le_sum (fun j hj => upper i hi j hj))
    _ = ∑ i ∈ q, ((D i).card:ℝ) * B i := by simp
    _ ≤ ∑ i ∈ q, (M:ℝ) * B i := by
      apply Finset.sum_le_sum
      intro i hi
      apply mul_le_mul_of_nonneg_right _ (hB i hi)
      exact_mod_cast counts i hi
    _ = (M:ℝ)*∑ i ∈ q, B i := by rw [Finset.mul_sum]

end Bgs.ResolvedTraceSampling

#print axioms Bgs.ResolvedTraceSampling.bin_span

#print axioms Bgs.ResolvedTraceSampling.energy_of_amplitude

#print axioms Bgs.ResolvedTraceSampling.finite_weighted_energy

#print axioms Bgs.ResolvedTraceSampling.sum_of_fibres
