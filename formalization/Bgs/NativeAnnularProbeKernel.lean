import Lean

/-! Exact scalar algebra kernels for the quantitative native annular/Clark
probe transfer. The multivariate Taylor estimates, Gaussian integral,
product-circle Poincaré, Fourier smoothing and native propagation hypotheses
are proved or cited in the companion note, not claimed formalized here. -/
namespace Bgs.NativeAnnularProbeKernel

/-- Fourth Taylor remainder after circular mean and variance replacement:
a is the absolute diagonal coefficient, s the off-diagonal row-square sum. -/
theorem signedRemainder (a s : Rat) (ha : 0 ≤ a) (hs : 0 ≤ s) :
    s*s+a*a*a*a+a*s+a*a*a+a*a ≤ 3*(a*a+(a*a+s)*(a*a+s)) := by
  have asq : 0 ≤ a*a := Rat.mul_nonneg ha ha
  have ssq : 0 ≤ s*s := Rat.mul_nonneg hs hs
  have aq := Rat.mul_nonneg asq asq
  have aa : 0 ≤ (a*a-a)*(a*a-a) := by
    by_cases h : 0 ≤ a*a-a
    · exact Rat.mul_nonneg h h
    · have h' : 0 ≤ -(a*a-a) := by grind
      have := Rat.mul_nonneg h' h'
      grind
  have ay : 0 ≤ (a-s)*(a-s) := by
    by_cases h : 0 ≤ a-s
    · exact Rat.mul_nonneg h h
    · have h' : 0 ≤ -(a-s) := by grind
      have := Rat.mul_nonneg h' h'
      grind
  have mix := Rat.mul_nonneg asq hs
  have guard : 0 ≤ a*a + (3/2)*(a*a*a*a) + (3/2)*(s*s) + 6*(a*a*s) +
       (1/2)*((a-s)*(a-s)) + (1/2)*((a*a-a)*(a*a-a)) := by
    have := Rat.mul_nonneg (show 0 ≤ (3/2:Rat) by grind) aq
    have := Rat.mul_nonneg (show 0 ≤ (3/2:Rat) by grind) ssq
    have := Rat.mul_nonneg (show 0 ≤ (6:Rat) by grind) mix
    have := Rat.mul_nonneg (show 0 ≤ (1/2:Rat) by grind) ay
    have := Rat.mul_nonneg (show 0 ≤ (1/2:Rat) by grind) aa
    grind
  grind

/-- Scalar majorant behind the uniform degree-weighted radial error. -/
theorem radialScalar (u a : Rat) (hu : 0 ≤ u) (h1 : u ≤ 1) (ha : u ≤ a) :
    u*u ≤ a := by
  have h := Rat.mul_le_mul_of_nonneg_left h1 hu
  grind

/-- Positivity of the averaged positive filter bounds the angular gradient;
the analytic PSD operator inequality gives the hypothesis h. -/
theorem gradientCap (g N μ : Rat) (hN : 0 < N) (_hg : 0 ≤ g)
    (_hμ : 0 ≤ μ) (h : N*g ≤ 4*μ*μ) :
    g ≤ 4*μ*μ/N := by
  have hp := Rat.ne_of_gt hN
  have hc := Rat.div_mul_cancel (a := 4*μ*μ) hp
  apply Rat.le_of_mul_le_mul_right (c := N) _ (by grind)
  grind

/-- Normalization of the Herglotz Cayley map uses |1+w|>=|w|
and |1+Aw|>=1 for the right half-plane. -/
theorem cayleyNorm (r t d1 d2 : Rat)
    (hr : 0 ≤ r) (ht : 0 ≤ t) (h1 : 1 ≤ d1) (h2 : r ≤ d2) :
    2*t*r ≤ 2*t*d1*d2 := by
  have hd : 0 ≤ d2 := by grind
  have h := Rat.mul_le_mul_of_nonneg_right h1 hd
  have ht2 : 0 ≤ 2*t := by grind
  have := Rat.mul_le_mul_of_nonneg_left h ht2
  have := Rat.mul_le_mul_of_nonneg_left h2 ht2
  grind

/-- With t=L^{-1/17}, the annular height t^4 and
the boundary square-root loss t^2 yield the same error exponent t. -/
theorem rateBalance (t : Rat) :
    t*t=t^2 ∧ (t^4:Rat)^3*(t^4)*t=t^17 ∧ (t^2:Rat)^2=t^4 := by
  grind

/-- At fixed base count n the common phase floor changes counts by at most
one, regardless of the native eigenvalue multiplicities. -/
theorem countShift (n : Int) (l r : Bool) :
    n-1 ≤ n+(if l then 1 else 0)-(if r then 1 else 0) ∧
    n+(if l then 1 else 0)-(if r then 1 else 0) ≤ n+1 := by
  cases l <;> cases r <;> omega

#print axioms signedRemainder
#print axioms radialScalar
#print axioms gradientCap
#print axioms cayleyNorm
#print axioms rateBalance
#print axioms countShift
end Bgs.NativeAnnularProbeKernel
