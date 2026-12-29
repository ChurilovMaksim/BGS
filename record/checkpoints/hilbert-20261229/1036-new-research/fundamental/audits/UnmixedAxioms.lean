import Lean
/-! Prefix preservation and rank-one slot algebra in the fully unmixed construction. -/
namespace Bgs.UnmixedTraceControlFinite

theorem oppositeStep (D S A : Rat) (hb : -D≤S ∧ S≤D) (ha : -D≤A ∧ A≤D)
 (hs : (0≤S ∧ A≤0) ∨ (S≤0 ∧ 0≤A)) : -D≤S+A ∧ S+A≤D := by
 rcases hs with h|h <;> grind

theorem repairedLabel (s e c b : Rat) (hs : -e≤s ∧ s≤e) (hc : 0≤c) (hb : 0≤b) :
 -e-b ≤ s+c ∧ s+c ≤ e+c+b := by grind

/-- Integer-coordinate torus evaluation has a nonzero two-row determinant at
 distinct labels. The analytic Haar-projection result is separate. -/
theorem twoProjectionRows (x y : Int) (h : x<y) : 0<1*y-1*x := by omega

theorem patchCoupling (bad rest capacity : Nat)
 (h : bad+rest≤capacity+rest) : bad≤capacity := by omega

end Bgs.UnmixedTraceControlFinite
#print axioms Bgs.UnmixedTraceControlFinite.oppositeStep
#print axioms Bgs.UnmixedTraceControlFinite.repairedLabel
#print axioms Bgs.UnmixedTraceControlFinite.twoProjectionRows
#print axioms Bgs.UnmixedTraceControlFinite.patchCoupling
