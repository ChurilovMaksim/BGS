import Lean

/-! Exact rational kernels for the pressure-envelope intersection.
No assertion here formalizes the exponential or limiting native law. -/
namespace Bgs.NativeImprovedPressureRadiusFinite

/-- Multiply the crossing-scale exponent by P to avoid real-log machinery. -/
theorem crossingExponent (p b x : Rat) :
    -p/2+(p+x)*(1-b)=p*(1/2-b)+(1-b)*x := by grind

/-- The first improved exponent at the old pressure radius is strictly
negative since the native power saving is positive. -/
theorem firstRadiusStrict (p b : Rat) (hp : 0<p) (hb : 0<b) :
    p*(1/2-b) < p/2*(1-b) := by
  have h : 0 < p*b := Rat.mul_pos hp hb
  grind

/-- The second constraint also moves strictly outward when the prefix
length grows by a positive amount. -/
theorem secondRadiusStrict (p a : Rat) (hp : 0<p) (ha : 0<a) :
    1 < 1+p*a := by
  have h : 0 < p*a := Rat.mul_pos hp ha
  grind

end Bgs.NativeImprovedPressureRadiusFinite
