import Mathlib.Tactic

/-! Finite rational hinge and dual kernels only; no native spectral convergence
or analytic triangle coefficient estimate is formalized. -/
namespace Bgs.NativeEveryPlateauVariationFinite

/-- The nonzero numerator shifts in the high-period two-single cell have
zero clipped capacity. -/
theorem high_hinge (N m d : ℕ) (h : N<d) :
  min (m-d) N - min (m-d) (N-d) - min (m-d) (N-2*d) = min (m-d) N := by
  have h1 : N-d=0 := by omega
  have h2 : N-2*d=0 := by omega
  simp [h1,h2]

/-- The bounded period multiplier and the known matched signed net give the
same-weight dual inequality. -/
theorem dual (F W Q p n V err : ℚ)
  (hnet : V=W+p-n) (hd : F*n≥Q-V-err) :
  p+(F-1)*n≥Q-W-err := by linarith

/-- Generic translation from the weighted inequality to variation. -/
theorem variation (F p n delta : ℚ) (hf : F≥2) (hp : 0≤p)
  (h : p+(F-1)*n≥delta) : (F-1)*(p+n)≥delta := by
  have h1 : 0≤(F-2)*p := mul_nonneg (by linarith) hp
  nlinarith

/-- Under zero net discrepancy the two signs have identical mass. -/
theorem equal_signs (F p n delta : ℚ) (h : p=n) (hd : F*n≥delta) :
  F*p≥delta ∧ F*n≥delta := by simp [h,hd]

/-- The factor (t-1)/t² increases on [1,2], expressed by clearing a
positive denominator product rather than relying on a derivative. -/
theorem monotone_cleared (l r : ℚ) (hl : 1≤l) (hlr : l≤r) (hr : r≤2) :
  (l-1)*r^2 ≤ (r-1)*l^2 := by
  have h0 : 0≤l-1 := by linarith
  have h1 : 0≤r-l := by linarith
  have h2 : 0≤2-r := by linarith
  have h3 : 0≤(r-l)*(2-r) := mul_nonneg h1 h2
  have h4 : 0≤(l-1)*(r-l) := mul_nonneg h0 h1
  have h5 : 0≤(l-1)*(r-l)*(2-r) := mul_nonneg h4 h2
  have hh : 0≤(r-l)*(l+r-l*r) := by
    have hh1 : 0≤(r-l)*(l+r-l*r) - (r-l)*(2-r) := by
      have hh2 : (r-l)*(l+r-l*r) - (r-l)*(2-r) = (r-l)*(r-1)*(2-l) := by ring
      rw [hh2]
      have hn : 0≤r-1 := by linarith
      have hN : 0≤2-l := by linarith
      exact mul_nonneg (mul_nonneg h1 hn) hN
    linarith
  nlinarith

#print axioms high_hinge
#print axioms dual
#print axioms variation
#print axioms equal_signs
#print axioms monotone_cleared
end Bgs.NativeEveryPlateauVariationFinite
