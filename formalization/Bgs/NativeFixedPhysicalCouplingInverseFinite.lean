import Std

/-! Scalar arithmetic gates for the fixed-physical-time Weyl score inverse.
The Weyl operator series and spectral-energy transfer are analytic proofs. -/
namespace Bgs.NativeFixedPhysicalCouplingInverse
set_option maxHeartbeats 0

theorem native_physical_tau_guard :
    4*((32 : Rat)+1)*(7*10^2)^2*10*(1/10^80) ≤ 1 ∧
    (7*10^2 : Rat)*10*(1/10^80) ≤ 1/2 := by grind

theorem series_numerator_bound (x : Rat) (hx : 0 ≤ x) (h : x ≤ 1/2) :
    2-x ≤ 8*(1-x)^2 := by
  have ha : (1/2 : Rat) ≤ 1-x := by grind
  have hp : 0 ≤ 1-x := by grind
  have p := Rat.mul_le_mul_of_nonneg_right ha hp
  have q := Rat.mul_le_mul_of_nonneg_left ha (by grind : (0 : Rat) ≤ 1/2)
  grind

theorem step_length_factor (l r : Rat) (hl : 1 ≤ l) (_hr : 1 ≤ r) :
    l*(1+(r-1)*l) ≤ l*l*r := by
  have h := Rat.mul_le_mul_of_nonneg_left hl (by grind : 0 ≤ l)
  grind

end Bgs.NativeFixedPhysicalCouplingInverse
#print axioms Bgs.NativeFixedPhysicalCouplingInverse.native_physical_tau_guard
#print axioms Bgs.NativeFixedPhysicalCouplingInverse.series_numerator_bound
#print axioms Bgs.NativeFixedPhysicalCouplingInverse.step_length_factor
