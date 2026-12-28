import Std
import Std.Tactic

/-! Finite algebraic guards shared by the bare-action fractional-charge
interpolation and the dense signed-resolution companion. They are rational
denominator, Fejer weight-budget and raw phase-compensation identities,
not formalizations of native W6, the thermodynamic estimates, or BGS. -/
namespace Bgs.NativeBareActionResolutionFinite

/-- Cleared exact denominator correction for the fixed low Fourier modes. -/
theorem reciprocalCorrection (N k : Rat) (hN : N ≠ 0) (hNk : N+k ≠ 0) :
    (N+k)*N*(1/(N+k)-1/N) = -k := by
  have p := Rat.div_mul_cancel (a := 1) hNk
  have q := Rat.div_mul_cancel (a := 1) hN
  grind

/-- Numerator of the quadratic-frequency weight of a positive Fejer bin. -/
theorem fejerWeightBudget (J k : Rat) (hJ : 0 ≤ J) (hk : 0 ≤ k) (hle : k ≤ J) :
    (1+k)^2*(J-k) ≤ (1+J)^2*J := by
  have h1 : 0 ≤ 1+k := by grind
  have h2 : 0 ≤ 1+J := by grind
  have hjk : 1+k ≤ 1+J := by grind
  have h3 := Rat.mul_le_mul_of_nonneg_left hjk h1
  have h4 := Rat.mul_le_mul_of_nonneg_right hjk h2
  have hsq : (1+k)^2 ≤ (1+J)^2 := by grind
  have hd : 0 ≤ J-k := by grind
  have h5 := Rat.mul_le_mul_of_nonneg_right hsq hd
  have h6 : J-k ≤ J := by grind
  have hs : 0 ≤ (1+J)^2 := by
    have := Rat.mul_nonneg h2 h2
    grind
  have h7 := Rat.mul_le_mul_of_nonneg_left h6 hs
  grind

/-- Raw leading compensation of the two opposite positive soft bins. -/
theorem oppositeSoftBinCompensation (S0 S1 S2 : Rat) :
    (2*S1+S2+S0)+(2*S1-S2-S0) = 4*S1 := by grind

#print axioms reciprocalCorrection
#print axioms fejerWeightBudget
#print axioms oppositeSoftBinCompensation

end Bgs.NativeBareActionResolutionFinite
