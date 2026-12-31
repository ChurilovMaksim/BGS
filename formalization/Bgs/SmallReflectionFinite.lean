import Mathlib

/-! Finite real algebra only. The diffusion generator, random vector laws,
infinite processes and dual PDE are not formalized. -/
namespace SmallReflectionFinite

theorem burgers_cancellation (x y c : ℝ) (kxy : ℝ)
    (h : kxy*(x-y) = -x*y-c^2) :
    (let dx := -x^2-c^2; let dy := -y^2-c^2; -x*dx-y*dy+kxy*(dx-dy) = -(x+y)*(dx+dy)) := by
  dsimp
  nlinarith [congrArg (fun z : ℝ => z*(x+y)) h]

-- The prior identity is polynomial; here a direct manipulation avoids
-- importing a derivative of a singular complex kernel.
theorem phase_scale (n pi : ℝ) (hn : 0 < n) (hp : 0 < pi) :
    1/(n*(n+1)) = (n/(2*pi^2*(n+1)))*(2*pi^2/n^2) := by
  have hn0 : n ≠ 0 := ne_of_gt hn
  have hp0 : pi ≠ 0 := ne_of_gt hp
  have hn1 : n+1 ≠ 0 := by positivity
  field_simp


theorem thinning_factor (B C s x : ℝ) (hB : 0 < B) (hC : C^2 = B^2*(1-s)) :
    (C^2+x^2)/(B^2+x^2) = 1-s*B^2/(B^2+x^2) := by
  have hn : B^2+x^2 ≠ 0 := by positivity
  rw [hC]
  field_simp
  ring

theorem inverse_thinning_factor (B C s x : ℝ) (hB : 0 < B) (hC : C^2 = B^2*(1+s)) :
    (C^2+x^2)/(B^2+x^2) = 1+s*B^2/(B^2+x^2) := by
  have hn : B^2+x^2 ≠ 0 := by positivity
  rw [hC]
  field_simp
  ring

theorem void_tail_envelope (B L x : ℝ) (hB : 0 < B) (hL : 0 < L) (hx : L^2 ≤ 4*x^2) :
    B^2/(B^2+x^2) ≤ 5*(B/L)^2 * (L^2/(L^2+x^2)) := by
  have hd : 0 < B^2+x^2 := by positivity
  have he : 0 < L^2+x^2 := by positivity
  have hl2 : L^2 ≠ 0 := by positivity
  rw [div_pow]
  have heq : 5 * (B^2 / L^2) * (L^2 / (L^2+x^2)) = 5*B^2/(L^2+x^2) := by field_simp
  rw [heq]
  apply (div_le_div_iff₀ hd he).2
  nlinarith [sq_nonneg B, mul_nonneg (sq_nonneg B) (sub_nonneg.mpr hx)]

#print axioms burgers_cancellation
#print axioms phase_scale
#print axioms thinning_factor
#print axioms inverse_thinning_factor
#print axioms void_tail_envelope
end SmallReflectionFinite
