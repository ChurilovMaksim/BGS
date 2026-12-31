import Lean

/-! Exact bounded rational kernels used in orthogonal POVM rounding and
stationary-pole sign recovery. Matrix analytic and hyperbolic theorems
are proved in their separate analytic sources, not in this file. -/
namespace Bgs.EntropyPVMPoleFinite

theorem lowThreshold (t : Rat) (h0 : 0 ≤ t) (h1 : t ≤ 1/2) :
    t^2 ≤ t*(1-t) ∧ t ≤ 2*t*(1-t) := by
  have hp := Rat.mul_nonneg h0 (show 0 ≤ 1-2*t by grind)
  grind

theorem highThreshold (t : Rat) (h0 : 1/2 ≤ t) (h1 : t ≤ 1) :
    (1-t)^2 ≤ t*(1-t) ∧ 1-t ≤ 2*t*(1-t) := by
  have hp := Rat.mul_nonneg (show 0 ≤ 1-t by grind) (show 0 ≤ 2*t-1 by grind)
  grind

theorem stationaryAccretive (e d : Rat) (he1 : e ≤ 1) (hd1 : d ≤ 1) :
    d ≤ (2-e+e*d)/2 := by
  have hp := Rat.mul_nonneg (show 0 ≤ 2-e by grind) (show 0 ≤ 1-d by grind)
  grind

theorem eigenLens (e x y : Rat) (he1 : e ≤ 1)
    (hx : 0 ≤ x) (h : x^2+y^2 ≤ e*x) :
    (1-x)^2+y^2 ≤ 1 := by
  have hp := Rat.mul_nonneg (show 0 ≤ 2-e by grind) hx
  grind

theorem coefficientBounds (r t : Rat) (h1 : -r ≤ t) (h2 : t ≤ r) :
    0 ≤ r-t ∧ r-t ≤ 2*r := by grind

theorem stationaryNumerator (e q d h z : Rat) :
    (q+e*h)*(1-z)+e*d = (q+e*h+e*d)-z*(q+e*h) := by grind

theorem roundWeight (a t : Rat) : a - a*t = a*(1-t) := by grind

#print axioms lowThreshold
#print axioms highThreshold
#print axioms stationaryAccretive
#print axioms eigenLens
#print axioms coefficientBounds
#print axioms stationaryNumerator
#print axioms roundWeight
end Bgs.EntropyPVMPoleFinite
