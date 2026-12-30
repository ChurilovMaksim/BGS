import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Tactic

namespace Bgs.TranslationInvariantDppCubicWardFinite

noncomputable def cubicKernel (a h d : ℝ) : ℝ := Real.exp (-2*a*d)*(1+1/a+d-2*h)

/-- The combined pair/triple integrand derivative, with the essential gap sign. -/
theorem cubicKernelDerivative (a h d : ℝ) (ha : 0 < a) :
    HasDerivAt (cubicKernel a h) (-Real.exp (-2*a*d)*(1+2*a*(1+d-2*h))) d := by
  have he : HasDerivAt (fun x : ℝ => -2*a*x) (-2*a) d := by
    simpa using (hasDerivAt_id d).const_mul (-2*a)
  have he' := (Real.hasDerivAt_exp (-2*a*d)).comp d he
  have hl : HasDerivAt (fun x : ℝ => 1+1/a+x-2*h) 1 d := by
    simpa using (((hasDerivAt_id d).const_add (1+1/a)).sub_const (2*h))
  have hprod := he'.mul hl
  change HasDerivAt (cubicKernel a h)
      (Real.exp (-2*a*d)*(-2*a)*(1+1/a+d-2*h)+Real.exp (-2*a*d)*1) d at hprod
  convert hprod using 1
  field_simp [ha.ne']
  ring

/-- Allowed quantile distances make the derivative strictly negative. -/
theorem slopeNegative (a h d : ℝ) (ha : 0 < a) (hh : h ≤ 1) (hd : h ≤ d) :
    -Real.exp (-2*a*d)*(1+2*a*(1+d-2*h)) < 0 := by
  have hn : 0 ≤ 1+d-2*h := by linarith
  have hp : 0 < 1+2*a*(1+d-2*h) := by nlinarith [mul_nonneg ha.le hn]
  exact mul_neg_of_neg_of_pos (neg_neg_of_pos (Real.exp_pos _)) hp

theorem cubicKernelStrictAnti (a h : ℝ) (ha : 0 < a) (hh : h ≤ 1) :
    StrictAntiOn (cubicKernel a h) (Set.Ici h) := by
  refine strictAntiOn_of_deriv_neg (convex_Ici h) ?_ ?_
  · exact (continuous_iff_continuousAt.2 (fun x => (cubicKernelDerivative a h x ha).continuousAt)).continuousOn
  · intro x hx
    rw [(cubicKernelDerivative a h x ha).deriv]
    exact slopeNegative a h x ha hh (le_of_lt (by simpa using hx))

/-- Deficit controls the two-sided median displacement by the elementary crossing argument. -/
theorem medianBudget (J L R c Δ : ℝ) (hc : 0<c)
    (hL : L/2 ≤ J) (hR : R/2 ≤ J) (hΔ : c*J≤Δ) : c*(L+R) ≤ 4*Δ := by
  have h0 : L+R≤4*J := by linarith
  nlinarith [mul_nonneg hc.le (sub_nonneg.mpr h0)]

/-- The integrated interval primitive has exactly the combined sign. -/
theorem intervalDerivative (a h : ℝ) (ha : 0<a) :
    HasDerivAt (fun x : ℝ => (1-x)^2*Real.exp (-2*a*x))
       (-2*a*((1-h)*cubicKernel a h h)) h := by
  have hl : HasDerivAt (fun x : ℝ => 1-x) (-1) h := by
    have hh := (hasDerivAt_const h (1:ℝ)).sub (hasDerivAt_id h)
    change HasDerivAt (fun x : ℝ => 1-x) (0-1) h at hh
    simpa using hh
  have hp := hl.mul hl
  have he : HasDerivAt (fun x : ℝ => -2*a*x) (-2*a) h := by
    simpa using (hasDerivAt_id h).const_mul (-2*a)
  have he' := (Real.hasDerivAt_exp (-2*a*h)).comp h he
  have hprod := hp.mul he'
  change HasDerivAt (fun x : ℝ => ((1-x)*(1-x))*Real.exp (-2*a*x))
      (((-1)*(1-h)+(1-h)*(-1))*Real.exp (-2*a*h) +
          ((1-h)*(1-h))*(Real.exp (-2*a*h)*(-2*a))) h at hprod
  convert hprod using 1
  · funext x
    rw [pow_two]
  · unfold cubicKernel
    field_simp [ha.ne']
    ring

end Bgs.TranslationInvariantDppCubicWardFinite
#print axioms Bgs.TranslationInvariantDppCubicWardFinite.cubicKernelDerivative
#print axioms Bgs.TranslationInvariantDppCubicWardFinite.slopeNegative
#print axioms Bgs.TranslationInvariantDppCubicWardFinite.cubicKernelStrictAnti
#print axioms Bgs.TranslationInvariantDppCubicWardFinite.medianBudget
#print axioms Bgs.TranslationInvariantDppCubicWardFinite.intervalDerivative
