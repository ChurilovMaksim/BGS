import Lean

/-! Exact finite rational algebra used in the pressure-scale and curved-contour proof.
    This file does not formalize the complex-analysis estimates or the Sine-process limit. -/
namespace Bgs.NativeCriticalPressureFinite

/-- Squared Cayley modulus decomposition gives the real/imaginary Poisson factors. -/
theorem cayley_decomposition (x y : Rat) :
    ((1+x)^2+y^2)*((1-x)^2+y^2) = (1-x^2-y^2)^2+4*y^2 := by grind

/-- The truncated Wiener algebra contraction leaves this exact nonnegative-numerator loss. -/
theorem schur_peeling_identity (l a h : Rat) (hstep : h*(1-a*l) = l-a) :
    (l-h)*(1-a*l) = a*(1-l^2) := by grind

/-- The globally curved saddle has positive-coordinate Jacobian D(1+b'^2). -/
theorem saddle_jacobian (t rx ry bp : Rat)
    (h : (1-t*ry/2)*bp=t*rx/2) :
    (1-t*ry/2)+t*rx*bp/2=(1-t*ry/2)*(1+bp^2) := by
  have hh := congrArg (fun z : Rat => z*bp) h
  grind

/-- The heat/height equation cancels the full graph derivative in the horizontal action. -/
theorem graph_action (s phi t b re im bp : Rat) (hb : 2*b=t*re) :
    (s-phi)+t*im/2+(-b+t*re/2)*bp=(s+t*im/2)-phi := by grind

/-- Pole-exponent decomposition after removing the local first-order gauge. -/
theorem gauge_exponent (s theta phi s0 theta0 : Rat) :
    (phi-theta)*(s-(theta+phi)/2) - (phi-theta)*(s0-theta0) =
      (phi-theta)*((s-theta)-(s0-theta0))-(phi-theta)^2/2 := by grind

/-- Finite rational guard for the clock midpoint's derivative relative to one. -/
theorem critical_four (a : Rat) : (1 < a/4) ↔ (4<a) := by grind

end Bgs.NativeCriticalPressureFinite
