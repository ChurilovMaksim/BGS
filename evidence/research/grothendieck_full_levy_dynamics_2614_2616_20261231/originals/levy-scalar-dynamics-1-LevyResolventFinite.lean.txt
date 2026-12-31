import Mathlib
/-! Scalar finite algebra for the real-shift resolvent. No infinite
semigroup, weak convergence, or Tauberian passage formalized. -/
namespace LevyResolventFinite

theorem fraction (c p q : ℝ) (hc : 0 < c) (hp : 0 < p) (hq : 0 < q) :
    (let a := c/(c+p); let b := c/(c+q);
     (a+b-2*a*b)/(1-a*b) = c*(p+q)/(c*(p+q)+p*q)) := by
  dsimp
  have hcp : c+p ≠ 0 := by positivity
  have hcq : c+q ≠ 0 := by positivity
  have hd : c*(p+q)+p*q ≠ 0 := by positivity
  have hn : c/(c+p)+c/(c+q)-2*(c/(c+p))*(c/(c+q)) =
      c*(p+q)/((c+p)*(c+q)) := by
    field_simp [hcp,hcq]
    ring
  have hd' : 1-c/(c+p)*(c/(c+q)) =
      (c*(p+q)+p*q)/((c+p)*(c+q)) := by
    field_simp [hcp,hcq]
    ring
  rw [hn,hd']
  rw [div_div_div_cancel_right₀ (mul_ne_zero hcp hcq)]

theorem rate_fraction (c p q : ℝ) (hc : 0 < c) (hp : 0 < p) (hq : 0 < q) :
    c*(p+q)/(c*(p+q)+p*q) = c/(c+p*q/(p+q)) := by
  have hsum : p+q ≠ 0 := by positivity
  have hd : c*(p+q)+p*q ≠ 0 := by positivity
  have hd2 : c+p*q/(p+q) ≠ 0 := by positivity
  field_simp [hsum,hd,hd2]

theorem seam_telescope (x : ℕ → ℝ) (m : ℕ) :
    ∑ j ∈ Finset.range m, (x j-x (j+1)) = x 0-x m := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Finset.sum_range_succ, ih]
    ring

theorem characteristic_remainder (h t : ℝ) (hh : 0 < h) (ht : 0 ≤ t) :
    0 ≤ 1/(2*h)-1/(2*(h+2*t)) := by
  have hh2 : 0 < 2*(h+2*t) := by positivity
  have hh1 : 0 < 2*h := by positivity
  apply sub_nonneg.mpr
  exact one_div_le_one_div_of_le hh1 (by linarith)

theorem gamma_tail_fraction (c j : ℝ) (hj : 2 < j) :
    c^2/((j-1)*(j-2)) = c^2/(j-2)-c^2/(j-1) := by
  have h1 : j-1 ≠ 0 := by linarith
  have h2 : j-2 ≠ 0 := by linarith
  field_simp [h1,h2]
  ring

#print axioms fraction
#print axioms rate_fraction
#print axioms seam_telescope
#print axioms characteristic_remainder
#print axioms gamma_tail_fraction
end LevyResolventFinite
