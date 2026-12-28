import Std

/-! Finite arithmetic kernels for the *synthetic* information obstruction.
These are not a physical realization nor a proof about native U. -/
namespace Bgs.MarkedPinInformationObstructionFinite

/-- Count k zero events and two signs for each unordered pair of blocks,
clearing the binomial two denominator. -/
theorem excluded_union_count (k : Int) : k+k*(k-1)=k*k := by grind

/-- Fourier overwrite changes the sum (pin) by M identical coefficients
when that coefficient times carrier cardinal M is delta. -/
theorem pin_shift (M d old new : Int) (h : M*d=new-old) : old+M*d=new := by omega

/-- Exact distribution-preserving swap of two mark values leaves any
scalar test's two-term sum unchanged. -/
theorem exchange_sum (x y : Int) : x+y=y+x := Int.add_comm x y

/-- Exact square-root scale of the constant coefficient perturbation,
written without square roots for a carrier of size M and delta/M. -/
theorem square_budget_cleared (M delta c : Rat) (h : M*c=delta) :
    M*(M*c*c)=delta*delta := by grind

/-- Fixed native triangular-squared test integral, using the elementary
ramp integral of length 1/4: 2 * 16 * (1/12) = 8/3. -/
theorem canonical_integral : (2*16*3 : Int)=8*12 := by decide

end Bgs.MarkedPinInformationObstructionFinite
#print axioms Bgs.MarkedPinInformationObstructionFinite.excluded_union_count
#print axioms Bgs.MarkedPinInformationObstructionFinite.pin_shift
#print axioms Bgs.MarkedPinInformationObstructionFinite.exchange_sum
#print axioms Bgs.MarkedPinInformationObstructionFinite.square_budget_cleared
#print axioms Bgs.MarkedPinInformationObstructionFinite.canonical_integral
