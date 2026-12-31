import Mathlib
/-! Bounded real algebra for invariant-tag level scaling and shifted interval.
No point process, conditional law or Markov limit is formalized. -/
namespace EscapedTagFinite

theorem compensated_scale (l x R : ℝ) (hl : 0 < l) (hx : x ≠ 0) (hR : 0 < R) :
    l*(1/(l*x) - (l*x)/((l*R)^2+(l*x)^2)) =
      1/x-x/(R^2+x^2) := by
  have hl0 : l ≠ 0 := ne_of_gt hl
  have hd : R^2+x^2 ≠ 0 := by positivity
  have hdl : (l*R)^2+(l*x)^2 ≠ 0 := by positivity
  field_simp [hl0,hx,hd,hdl]

theorem shifted_interval (t l g L : ℝ) (hl : 0 < l) (hL : |g| < L) :
    t*l*(2*abs g/l)/(1+(L-abs g)/l) =
    2*t*abs g*l/(L-abs g+l) := by
  have hl0 : l ≠ 0 := ne_of_gt hl
  have hd : L-abs g+l ≠ 0 := by positivity
  have hd2 : 1+(L-abs g)/l ≠ 0 := by positivity
  field_simp [hl0,hd,hd2]
  have hdd : l+(L-abs g) ≠ 0 := by positivity
  field_simp [hdd]
  ring

theorem herglotz_tail_half (s b L : ℝ) (hs : L^2 ≤ s) (hb : 0 ≤ b) (hL : 0 < L) :
    (1:ℝ)/2 ≤ (s+L*b)/(s+2*L*b+L^2) := by
  have hden : 0 < s+2*L*b+L^2 := by nlinarith [sq_nonneg L, mul_nonneg (le_of_lt hL) hb]
  apply (le_div_iff₀ hden).2
  linarith

theorem shift_telescope (x y g l : ℝ) (_hl : 0 < l) :
    (x-g)/l-(y-g)/l = (x-y)/l := by
  ring

#print axioms compensated_scale
#print axioms shifted_interval
#print axioms herglotz_tail_half
#print axioms shift_telescope
end EscapedTagFinite
