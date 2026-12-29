import Lean
/-! Exact algebraic core of the two-scale covering radius and propagation choice. -/
namespace Bgs.NativeTrueModulusMultiplexFinite
theorem incompatiblePair (q t : Rat) (h : (q+1)*t < 1/2) :
    ¬ ((1:Rat)/2 ≤ (q+1)*t) := by grind
theorem strictSlack (t r h : Rat) (hs : 0 < t-r) (hh : h ≤ (t-r)/2) :
    r+h<t := by grind
theorem twoCoordinateSplit (q e x a : Rat) (h : (q+1)*x=e)
    (hy : a=e) : q*x-a = -x := by grind
theorem halfBudget (q : Rat) (hq : 0<q) : 0<q+1 := by grind
theorem witnessAt41 : ((41:Rat)+1)*(1/84)=1/2 ∧
    41*(1/84)-1/2=-(1/84:Rat) := by constructor <;> grind
theorem collisionImpossible : ¬ ((1:Rat)/2 ≤ (41+1)*(1/85)) := by grind
theorem propagatedSlack (D eta hi lo : Rat) (h : D*eta ≤ (hi-lo)/2)
    (ht : lo<hi) : D*eta+lo<hi := by grind
end Bgs.NativeTrueModulusMultiplexFinite
#print axioms Bgs.NativeTrueModulusMultiplexFinite.twoCoordinateSplit
#print axioms Bgs.NativeTrueModulusMultiplexFinite.collisionImpossible
#print axioms Bgs.NativeTrueModulusMultiplexFinite.propagatedSlack
