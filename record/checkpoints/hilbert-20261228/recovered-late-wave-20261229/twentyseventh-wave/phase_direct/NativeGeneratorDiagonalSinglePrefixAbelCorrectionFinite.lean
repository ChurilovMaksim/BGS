import Lean

/-! Exact finite constituents of the two-positive Fejér comparison. No
formalization of the spectral measure or any bounded native return budget. -/
namespace Bgs.NativeGeneratorDiagonalSinglePrefixAbelCorrectionFinite

/-- A nonnegative coefficient inside the middle half of the triangular
window is at most twice its weighted contribution. -/
theorem midpointWeight (c t : Rat) (hc : 0 ≤ c) (ht : 1 ≤ 2*t) :
    c ≤ 2*(t*c) := by
  have hp := Rat.mul_le_mul_of_nonneg_right ht hc
  grind

/-- A list of nonnegative weighted comparisons can be summed without
loss, including an empty counted block. -/
theorem sumComparisons (xs : List (Rat × Rat))
    (h : ∀ p ∈ xs, p.1 ≤ 2*p.2) :
    (xs.map Prod.fst).sum ≤ 2*(xs.map Prod.snd).sum := by
  induction xs with
  | nil => simp
  | cons p xs ih =>
    have hp := h p (by simp)
    have ht := ih (fun q hq => h q (by simp [hq]))
    simp at *
    grind

/-- Passing from the translated positive Fejer bound to the initial prefix. -/
theorem shiftedBlock (s translated central budget : Rat)
    (ht : s ≤ 2*translated) (hc : translated ≤ central)
    (hp : central ≤ budget) : s ≤ 2*budget := by grind

/-- Exact geometric cancellation behind repeated positive-block estimates. -/
theorem geometricStep (r x S : Rat) :
    (1-r)*(x+r*S)=x-r*x+r*((1-r)*S) := by grind

/-- The order d normalized triangular Fourier coefficients sum to d:
the central term plus twice the positive half.  Written after clearing
the integer-degree denominator. -/
theorem fejerRemoteBudget (n d : Rat) :
    n*d + n*d*(d-1)= n*d*d := by grind

end Bgs.NativeGeneratorDiagonalSinglePrefixAbelCorrectionFinite
#print axioms Bgs.NativeGeneratorDiagonalSinglePrefixAbelCorrectionFinite.midpointWeight
#print axioms Bgs.NativeGeneratorDiagonalSinglePrefixAbelCorrectionFinite.sumComparisons
#print axioms Bgs.NativeGeneratorDiagonalSinglePrefixAbelCorrectionFinite.shiftedBlock
#print axioms Bgs.NativeGeneratorDiagonalSinglePrefixAbelCorrectionFinite.geometricStep
#print axioms Bgs.NativeGeneratorDiagonalSinglePrefixAbelCorrectionFinite.fejerRemoteBudget
