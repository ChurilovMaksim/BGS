import Mathlib

namespace BGSScatteringScalarShift

-- Real part of exact scalar feedback Cayley correction, cleared denominator.
theorem cayley_real_cancel (q c : ℝ) :
    2 * (1 + q * c) - (1 + q*q + 2*q*c) - (1 - q*q) = 0 := by ring

-- Cross-multiplied identity controlling H_chi-H_0.
theorem phase_velocity_difference (q c : ℝ) :
    (1-q*q) * ((1+q)^2 - (1+q*q+2*q*c)) =
      (1-q*q) * (2*q*(1-c)) := by ring

-- Positive denominator, exact real+imaginary magnitude formula.
theorem denominator_magnitude (q c s : ℝ) (h : c*c+s*s=1) :
    (1+q*c)^2+(q*s)^2=1+q*q+2*q*c := by
  calc
    (1+q*c)^2+(q*s)^2 = 1+q*q*(c*c+s*s)+2*q*c := by ring
    _ = _ := by rw [h]; ring

#print axioms cayley_real_cancel
#print axioms phase_velocity_difference
#print axioms denominator_magnitude
end BGSScatteringScalarShift
