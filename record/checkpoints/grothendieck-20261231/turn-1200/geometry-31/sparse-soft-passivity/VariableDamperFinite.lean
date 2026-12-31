import Lean
namespace Bgs.VariableDamperFinite
theorem decrementIdentity (p c x y : Rat) :
  (y-x-p*c*y)^2-(y-x)^2 =
  p*c*(x*x-y*y-(y-x)^2)+p*p*c*c*y*y := by grind

theorem scalarDefectCancellation (r p : Rat) :
    (r-1)^2+(1-p)*r*r-1 = r*((2-p)*r-2) := by grind

theorem rankCostPower (n k : Nat) :
    n*(2*k) = 2*(n*k) := by ac_rfl

theorem weightedSlotCount (a b c d : Rat) :
    a+b+c+d=(a+c)+(b+d) := by grind
#print axioms decrementIdentity
#print axioms scalarDefectCancellation
#print axioms rankCostPower
#print axioms weightedSlotCount
end Bgs.VariableDamperFinite
