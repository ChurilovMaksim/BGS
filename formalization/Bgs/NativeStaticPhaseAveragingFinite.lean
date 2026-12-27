import Mathlib

/-! Finite algebraic kernels for the all-carrier static determinant comparison,
minimal-port averaging and quantitative phase-lattice diagnostic. This module
certifies only polynomial/rational identities, not the analytic transfer,
unitary spectral theorem, DPP statements or the fixed-map asymptotics. -/
namespace Bgs.NativeStaticPhaseAveragingFinite

/-- Scalar Schur determinant cross multiplication, no invertibility needed. -/
theorem scalar_schur_numerator (a b c d z : ℂ) :
    (1-a)*(1-z*d)-z*b*c = 1-a-z*(d-(a*d-b*c)) := by ring

/-- Real-coordinate numerator of the positivity identity on the unit circle. -/
theorem circle_scalar_positivity (x y u v : ℝ) (hu : u^2+v^2=1) :
    2*((1-x)*(1-u)-y*v)*(1-x*u+y*v) -
      2*(-(1-x)*v-y*(1-u))*(x*v+y*u) =
      (1-x^2-y^2)*((1-u)^2+v^2) := by
  calc
    _ = (1-x^2-y^2)*((1-u)^2+v^2) -
        (u^2+v^2-1)*(x^2-2*x+y^2+1) := by ring
    _ = _ := by rw [hu]; ring

/-- Two-port independent-phase discriminant factorization. -/
theorem two_port_discriminant (loss b c : ℝ) :
    (loss+b^2+c^2)^2-4*b^2*c^2 =
      (loss+(b-c)^2)*(loss+(b+c)^2) := by ring

/-- Correlated phase identity for squared distances, in real coordinates. -/
theorem correlated_phase_distance (a b c d : ℝ) :
    (1-a*c-b*d)^2+(a*d-b*c)^2 =
       (a-c)^2+(b-d)^2+(1-a^2-b^2)*(1-c^2-d^2) := by ring

/-- The actual registered return deficit yields this exact void fraction. -/
theorem half_tooth_void_fraction :
    (1:ℚ) - (3585/100000)*(41/5) = 70603/100000 := by norm_num

/-- The geometric displacement of a unit-support interval has bounded measure. -/
theorem phase_cubic_integral (h k d : ℝ) :
    h^3-(h-k*d/2)^3 =
       3*h^2*k*d/2 - 3*h*k^2*d^2/4 + k^3*d^3/8 := by ring

#print axioms scalar_schur_numerator
#print axioms circle_scalar_positivity
#print axioms two_port_discriminant
#print axioms correlated_phase_distance
#print axioms half_tooth_void_fraction
#print axioms phase_cubic_integral
end Bgs.NativeStaticPhaseAveragingFinite
