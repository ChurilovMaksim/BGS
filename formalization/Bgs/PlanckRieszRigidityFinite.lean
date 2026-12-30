import Mathlib.Analysis.Real.Sqrt
import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Tactic

/-! Scoped finite/functional-analytic kernels for the simultaneous physical Riesz comparison.
No spectral-limit or full native Riesz-theorem formalization is claimed. -/
namespace Bgs.PlanckRieszRigidityFinite
open scoped BigOperators

/-- Each of the two reciprocal square-root weights is paid once, including all block multiplicities. -/
theorem weighted_bilinear_cauchy {ι : Type*} (s : Finset ι) (w v z : ι → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hz : ∀ i, 0 ≤ z i)
    (hV : ∑ i ∈ s, v i^2 ≤ 1) (hZ : ∑ i ∈ s, z i^2 ≤ 1) :
    (∑ i ∈ s, w i*v i)*(∑ i ∈ s, w i*z i) ≤ ∑ i ∈ s, w i^2 := by
  have hc (f : ι → ℝ) (hf : ∑ i ∈ s, f i^2 ≤ 1) :
      ∑ i ∈ s, w i * f i ≤ Real.sqrt (∑ i ∈ s, w i^2) := by
    calc
      _ ≤ Real.sqrt (∑ i ∈ s, w i^2) * Real.sqrt (∑ i ∈ s, f i^2) :=
        Real.sum_mul_le_sqrt_mul_sqrt s w f
      _ ≤ Real.sqrt (∑ i ∈ s, w i^2) * 1 := by
        apply mul_le_mul_of_nonneg_left _ (Real.sqrt_nonneg _)
        simpa using Real.sqrt_le_sqrt hf
      _ = _ := mul_one _
  calc
    _ ≤ Real.sqrt (∑ i ∈ s, w i^2) * Real.sqrt (∑ i ∈ s, w i^2) :=
      mul_le_mul (hc v hV) (hc z hZ)
        (Finset.sum_nonneg fun i _ => mul_nonneg (hw i) (hz i)) (Real.sqrt_nonneg _)
    _ = _ := Real.mul_self_sqrt (Finset.sum_nonneg fun i _ => sq_nonneg (w i))

/-- The polar-unit factor in an invertible weighted resolvent can be kept outside a Neumann perturbation. -/
theorem factored_neumann {R : Type*} [NormedRing R] [HasSummableGeomSeries R]
    (j : Rˣ) (z : R) (h : ‖(↑(j⁻¹) : R)*z‖<1) : IsUnit ((j:R)-z) := by
  have hh : IsUnit (1-(↑(j⁻¹):R)*z) := isUnit_one_sub_of_norm_lt_one h
  convert j.isUnit.mul hh using 1
  simp [mul_sub, ← mul_assoc]

/-- Every positive bare tooth trace may be used in a trace estimate without making the mark commute. -/
theorem trace_weight_budget {ι : Type*} (s : Finset ι) (mass w : ι → ℝ) (cap : ℝ)
    (hm : ∀ i ∈ s, mass i ≤ cap) (hw : ∀ i ∈ s, 0 ≤ w i) :
    (∑ i ∈ s, w i*mass i) ≤ cap * (∑ i ∈ s, w i) := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum fun i hi => by
    simpa [mul_comm] using mul_le_mul_of_nonneg_left (hm i hi) (hw i hi)

/-- Entire-band positive mass transfer from a relative individual Riesz error. -/
theorem band_abs_transfer (v w e c : ℝ) (hw : w≤c) (he : |v-w|≤e) :
    v ≤ c+e := by
  have h := (abs_le.mp he).2
  linarith

/-- Certified endpoint rational guards from the final two-shore contour at level 27. -/
theorem level27_guard (l d : ℚ) (hL : l≤121/10) (hd : 0≤d) (hD : d≤4861/100000) :
    (8901/1000)*(1+(l/6)*d/(1-d)) < 985/100 := by
  have hden : 0 < 1-d := by linarith
  have ha : l*d≤(121/10)*(4861/100000 : ℚ) :=
    mul_le_mul hL hD hd (by norm_num)
  have hb : (l/6)*d/(1-d) < (985/100)/(8901/1000 : ℚ)-1 := by
    rw [div_lt_iff₀ hden]
    nlinarith
  nlinarith

end Bgs.PlanckRieszRigidityFinite
