import Mathlib.LinearAlgebra.Matrix.Charpoly.Coeff
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Tactic

open scoped BigOperators
namespace Bgs.StationaryHermitianDiagonalPoissonFinite

/-- The diagonal-shift expansion into principal minors, over any commutative ring. -/
theorem diagonalShiftPrincipalMinors {n R : Type*} [Fintype n] [DecidableEq n]
    [CommRing R] (G : Matrix n n R) (d : R) :
    Matrix.det (G + d • (1 : Matrix n n R)) =
      ∑ s : Finset n, d ^ (Fintype.card n - s.card) *
        Matrix.det (G.submatrix (Subtype.val : s → n) (Subtype.val : s → n)) := by
  classical
  let D := (Matrix.detRowAlternating : (n → R) [⋀^n]→ₗ[R] R)
  change D (fun i => G i + (d • (1 : Matrix n n R)) i) = _
  conv_lhs => rw [show (fun i => G i + (d • (1 : Matrix n n R)) i) =
      (fun i => G i) + (fun i => (d • (1 : Matrix n n R)) i) from rfl]
  conv_lhs => rw [D.map_add_univ]
  refine Finset.sum_congr rfl ?_
  intro s hs
  have hscale : s.piecewise (fun i => G i) (fun i => (d • (1 : Matrix n n R)) i) =
      fun i => (if i ∈ s then 1 else d) • s.piecewise G (1 : Matrix n n R) i := by
    funext i j
    simp only [Finset.piecewise, Pi.smul_apply, smul_eq_mul]
    split_ifs <;> simp
  rw [hscale, D.map_smul_univ]
  have hprod : (∏ i : n, if i ∈ s then (1 : R) else d) = d ^ (Fintype.card n - s.card) := by
    rw [Finset.prod_ite]
    simp [Finset.filter_not, Finset.card_sdiff]
  rw [hprod, smul_eq_mul]
  change d ^ (Fintype.card n - s.card) * Matrix.det (Matrix.of (s.piecewise G.row (1 : Matrix n n R).row)) = _
  rw [Matrix.det_piecewise_one_eq_submatrix_det]

/-- Expected finite random matrix positivity with a bounded diagonal forces a quadratic-form limit. -/
theorem samplePositivityLimit (q c : ℝ) (h : ∀ n : ℕ, 0 ≤ c + (n : ℝ) * q) : 0 ≤ q := by
  by_contra hn
  have hq : 0 < -q := by linarith
  obtain ⟨n, hn⟩ := exists_nat_gt (c/(-q))
  have hc : c < (n : ℝ) * (-q) := (div_lt_iff₀ hq).1 hn
  linarith [h n]

/-- A positive exponential factor cannot conceal an inadmissible eigenvalue in the PGF. -/
theorem pgfRootObstruction (l : ℝ) (h : ∀ z ∈ Set.Ioo (0 : ℝ) 1, 1+(z-1)*l ≠ 0) : l ≤ 1 := by
  by_contra hn
  have hl : 1 < l := lt_of_not_ge hn
  have hl0 : 0 < l := by linarith
  have hinv : 0 < 1/l := one_div_pos.mpr hl0
  have hinv1 : 1/l < 1 := (div_lt_iff₀ hl0).2 (by simpa using hl)
  have hz : (1-1/l) ∈ Set.Ioo (0 : ℝ) 1 := ⟨by linarith, by linarith⟩
  have he := h (1-1/l) hz
  have heq : 1+((1-1/l)-1)*l = 0 := by field_simp [hl0.ne']; ring
  exact he heq

noncomputable def intervalEnergy (a l : ℝ) : ℝ := l/a - (1-Real.exp (-2*a*l))/(2*a^2)

/-- Interval spectral energy strictly increases with its mass, including all subunit masses. -/
theorem intervalEnergyDerivative (a l : ℝ) (ha : 0<a) :
    HasDerivAt (intervalEnergy a) ((1-Real.exp (-2*a*l))/a) l := by
  have hel : HasDerivAt (fun x : ℝ => -2*a*x) (-2*a) l := by
    simpa using (hasDerivAt_id l).const_mul (-2*a)
  have he := (Real.hasDerivAt_exp (-2*a*l)).comp l hel
  have hlin := (hasDerivAt_id l).div_const a
  have hfrac := ((hasDerivAt_const l (1:ℝ)).sub he).div_const (2*a^2)
  have h := hlin.sub hfrac
  change HasDerivAt (fun x : ℝ => x/a-(1-Real.exp (-2*a*x))/(2*a^2))
    (1/a-(0-Real.exp (-2*a*l)*(-2*a))/(2*a^2)) l at h
  unfold intervalEnergy
  convert h using 1
  field_simp [ha.ne']; ring

theorem intervalEnergyStrictMono (a : ℝ) (ha : 0<a) : StrictMonoOn (intervalEnergy a) (Set.Ici 0) := by
  refine strictMonoOn_of_deriv_pos (convex_Ici 0) ?_ ?_
  · exact (continuous_iff_continuousAt.2 (fun l => (intervalEnergyDerivative a l ha).continuousAt)).continuousOn
  · intro l hl
    rw [(intervalEnergyDerivative a l ha).deriv]
    have hl0 : 0<l := by simpa using hl
    have he : Real.exp (-2*a*l)<1 := Real.exp_lt_one_iff.mpr (by nlinarith [mul_pos ha hl0])
    exact div_pos (by linarith) ha

/-- The missing pure-Poisson intensity pays a linear spectral deficit. -/
theorem intervalEnergyMassBound (a l : ℝ) (ha : 0<a) (hl : 0≤l) (hu : l≤1) :
    intervalEnergy a l ≤ l*intervalEnergy a 1 := by
  have hconv := convexOn_exp.2 (Set.mem_univ (-2*a)) (Set.mem_univ (0:ℝ)) hl
      (sub_nonneg.mpr hu) (show l+(1-l)=1 by ring)
  simp only [smul_eq_mul, mul_zero, add_zero, Real.exp_zero, mul_one] at hconv
  rw [show l * (-2*a) = -2*a*l by ring] at hconv
  have hcoeff : l*(1-Real.exp (-2*a)) ≤ 1-Real.exp (-2*a*l) := by linarith
  have hdiv := div_le_div_of_nonneg_right hcoeff (show 0≤2*a^2 by positivity)
  calc intervalEnergy a l = l/a-(1-Real.exp (-2*a*l))/(2*a^2) := rfl
    _ ≤ l/a-(l*(1-Real.exp (-2*a)))/(2*a^2) := sub_le_sub_left hdiv _
    _ = l*intervalEnergy a 1 := by unfold intervalEnergy; ring_nf

end Bgs.StationaryHermitianDiagonalPoissonFinite
#print axioms Bgs.StationaryHermitianDiagonalPoissonFinite.diagonalShiftPrincipalMinors
#print axioms Bgs.StationaryHermitianDiagonalPoissonFinite.samplePositivityLimit
#print axioms Bgs.StationaryHermitianDiagonalPoissonFinite.pgfRootObstruction
#print axioms Bgs.StationaryHermitianDiagonalPoissonFinite.intervalEnergyDerivative
#print axioms Bgs.StationaryHermitianDiagonalPoissonFinite.intervalEnergyStrictMono
#print axioms Bgs.StationaryHermitianDiagonalPoissonFinite.intervalEnergyMassBound
