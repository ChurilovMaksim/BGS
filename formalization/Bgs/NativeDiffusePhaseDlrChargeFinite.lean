import Std
/-! Exact finite charge-count and union arithmetic, not formalization of
DLR, trigonometric characteristic functions or semiclassical stability. -/
namespace Bgs.NativeDiffusePhaseDlrChargeFinite

/-- A path's outgoing and incoming counts have equal total length. -/
theorem balancedCharge (out inc m : Int) (ho : out=m) (hi : inc=m) :
    out-inc=0 := by omega

/-- Absolute charge can be bounded by the unsigned number of endpoint visits. -/
theorem absoluteChargeBudget (x y : Int) (hx : 0≤x) (hy : 0≤y) :
    -(x+y)≤x-y ∧ x-y≤x+y := by omega

/-- Uniform-origin coupling costs at most the sum of the per-test budgets. -/
theorem countUnionBudget (a b c e : Nat) (ha : a≤e) (hb : b≤e) (hc : c≤e) :
    a+b+c≤3*e := by omega

/-- For a test synthetic polynomial amplitude a=N^(1/4) and charges N^(1/8),
the exponent in a²K/N is negative after clearing denominators. -/
theorem lowChargeExponent : (2*2+1-8 : Int)<0 := by decide

end Bgs.NativeDiffusePhaseDlrChargeFinite
#print axioms Bgs.NativeDiffusePhaseDlrChargeFinite.balancedCharge
#print axioms Bgs.NativeDiffusePhaseDlrChargeFinite.absoluteChargeBudget
#print axioms Bgs.NativeDiffusePhaseDlrChargeFinite.countUnionBudget
#print axioms Bgs.NativeDiffusePhaseDlrChargeFinite.lowChargeExponent
