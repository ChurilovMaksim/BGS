import Lean

/-! Rational finite implications for centered H-S distances, positive return and Fejer
    optimization. The spectral measure limit and free probability are not formalized here. -/
namespace Bgs.NativeTracialReturnFinite

/-- Reverse triangle on the return amplitude converts a Lipschitz bound to a squared budget. -/
theorem centered_return_bound (x y e : Rat) (he : 0≤e) (hy : 0≤y)
    (hx : 0≤x) (hxy : x-y≤e) : x^2 ≤ 2*y^2+2*e^2 := by
  have ha := Rat.mul_nonneg (show 0≤y+e-x by grind) (show 0≤y+e+x by grind)
  have hb : 0≤(y-e)^2 := Lean.Grind.OrderedRing.sq_nonneg
  grind

/-- The positive triangle coefficient vanishes at the endpoint and stays above one half
    at distances up to half the radius, after clearing denominators. -/
theorem triangular_domination (h x : Rat) (hh : 2*x≤h) :
    h ≤ 2*(h-x) := by grind

/-- Positivity of every Fourier coefficient gives a central upper bound for
    every shift's real Fejer sum, one pair of harmonics at a time. -/
theorem centered_fejer_pair (w s c : Rat) (hw : 0≤w) (hs : 0≤s) (hc : c≤1) :
    2*w*s*c ≤ 2*w*s := by
  have h := Rat.mul_nonneg (Rat.mul_nonneg hw hs) (show 0 ≤ 1-c by grind)
  grind

/-- Exact real-imaginary telescoping with phase of unit norm, including scalar gauge. -/
theorem unitary_rotation (r i c s : Rat) (h : c^2+s^2=1) :
    (r*c-i*s)^2+(r*s+i*c)^2=r^2+i^2 := by
  have h1 := congrArg (fun z : Rat => z*r^2) h
  have h2 := congrArg (fun z : Rat => z*i^2) h
  grind

/-- Integer-scale balance h³ e² ≤ 1 after choosing h below e^(-2/3). -/
theorem balancing (h e : Rat) (he : h^3*e^2≤1) :
    h*(h^2*e^2)≤1 := by grind

/-- Abstract compact limiting-kernel argument's local/far mass decomposition. -/
theorem central_tail (a b q z : Rat) (hb : 0≤b) (hq : q≤z) :
    a+b*q≤a+b*z := by
  have h := Rat.mul_nonneg hb (show 0 ≤ z-q by grind)
  grind

end Bgs.NativeTracialReturnFinite
