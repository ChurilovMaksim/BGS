import Mathlib

namespace BGSScatteringRatio

-- Exact numerator after substituting u_phase=(c+i)/(c-i), cleared denominator.
theorem cot_ratio_factor (c u : ℂ) :
    (c-Complex.I) - u*(c+Complex.I) =
      -Complex.I*(1+u)+(1-u)*c := by ring

-- Cross-multiplied scalar prefactor decomposition, no division at poles.
theorem cot_prefactor_identity (u c : ℂ) :
    (-Complex.I)*(1+u)+(-Complex.I)*(Complex.I*(1-u)*c) =
      (c-Complex.I)-u*(c+Complex.I) := by
  calc
    (-Complex.I)*(1+u)+(-Complex.I)*(Complex.I*(1-u)*c) =
        (-Complex.I)*(1+u) - Complex.I^2*(1-u)*c := by ring
    _ = _ := by rw [Complex.I_sq]; ring

#print axioms cot_ratio_factor
#print axioms cot_prefactor_identity
end BGSScatteringRatio
