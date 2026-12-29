import Lean

/-! Exact finite rank/localization and absorption constituents, not a
formalization of the semiclassical all-energy theorem, random spectral
motion, or any actual microscopic occupancy bound. -/
namespace Bgs.NativeLocalizedPhaseCriticalOccupancyTransportFinite

/-- The diagonal of an old spectral projection has termwise square
bounded by its uniform port cap times the diagonal itself. -/
theorem capTerm (x h : Rat) (hx : 0 ≤ x) (hh : x ≤ h) :
    x*x ≤ h*x := Rat.mul_le_mul_of_nonneg_right hh hx

/-- Summing the localized projection variance bound over all generator
ports costs exactly the trace, not the ambient dimension. -/
theorem localizedVariance (xs : List Rat) (h : Rat)
    (hx : ∀ x ∈ xs, 0 ≤ x ∧ x ≤ h) :
    (xs.map (fun x => x*x)).sum ≤ h*xs.sum := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have ha := hx a (by simp)
    have h1 := capTerm a h ha.1 ha.2
    have h2 := ih (fun x hmem => hx x (by simp [hmem]))
    simp at *
    grind

/-- Squared enlarged-bin mixed weight admits the precise two-score
Cauchy defect for two bins, after writing masses as squares. -/
theorem mixedTwoBinDefect (a b c d x y : Rat) :
   (a*a*x+c*c*y)*(b*b*x+d*d*y) -
      (a*b*x+c*d*y)*(a*b*x+c*d*y) =
       x*y*(a*d-b*c)*(a*d-b*c) := by grind

/-- The full-rank leakage bound and localized term combine additively. -/
theorem broadenedBudget (z s ell b n C : Rat) (hn : 0 ≤ n)
    (hz : z ≤ s+n*ell) (he : ell ≤ C*b) :
    z ≤ s+C*b*n := by
  have hp := Rat.mul_le_mul_of_nonneg_left he hn
  grind

/-- Critical noisy-source absorption is valid without a higher moment. -/
theorem sourceAbsorption (source target e : Rat)
    (h : source ≤ target + e*source) :
    (1-e)*source ≤ target := by grind

end Bgs.NativeLocalizedPhaseCriticalOccupancyTransportFinite
#print axioms Bgs.NativeLocalizedPhaseCriticalOccupancyTransportFinite.capTerm
#print axioms Bgs.NativeLocalizedPhaseCriticalOccupancyTransportFinite.localizedVariance
#print axioms Bgs.NativeLocalizedPhaseCriticalOccupancyTransportFinite.mixedTwoBinDefect
#print axioms Bgs.NativeLocalizedPhaseCriticalOccupancyTransportFinite.broadenedBudget
#print axioms Bgs.NativeLocalizedPhaseCriticalOccupancyTransportFinite.sourceAbsorption
