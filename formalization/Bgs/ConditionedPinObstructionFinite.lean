import Std

/-! Finite algebraic kernels for scalar single-point information-obstruction
conditioning. No physical matrix realization or native Gaussian proof. -/
namespace Bgs.ConditionedPinObstructionFinite

/-- The probability cap for a sparse minorized draw to equal the pin.
No independence after conditioning is encoded or assumed. -/
theorem sparse_atom (e nu u : Rat)
    (he : 0≤e ∧ e≤1) (hn : nu≤1) :
    (1-e)*nu+e*u≤1-(1-u)*e := by
  have h := Rat.mul_le_mul_of_nonneg_left hn (by grind : 0≤1-e)
  grind

/-- Conditional probability numerator remains bounded by the unconditional
pin mass (cleared denominator), even for a latent selector event. -/
theorem conditional_budget (a b p : Rat) (hab : a≤b) (hp : 0≤p) : p*a≤p*b :=
  Rat.mul_le_mul_of_nonneg_left hab hp

/-- A disjoint triple contributes at most one third of its total selector
budget; sum over disjoint triples and nonnegative leftovers. -/
theorem triple_budget (a b c s : Rat) (ha : s≤a) (hb : s≤b) (hc : s≤c) :
  3*s≤a+b+c := by grind

/-- Averaging a function changed at exactly one point of a uniform fiber
produces the same additive numerator change, divided by its unchanged size.
Here the identity is stated after clearing that denominator. -/
theorem uniform_fiber_delta (old new diff : Rat) (h : diff=new-old) : old+diff=new := by grind

end Bgs.ConditionedPinObstructionFinite
#print axioms Bgs.ConditionedPinObstructionFinite.sparse_atom
#print axioms Bgs.ConditionedPinObstructionFinite.conditional_budget
#print axioms Bgs.ConditionedPinObstructionFinite.triple_budget
#print axioms Bgs.ConditionedPinObstructionFinite.uniform_fiber_delta
