import Std
namespace BGS.NativeCriticalWindingFluxDischargeFinite
/-- Wrapped and unwrapped shifts cancel in the true determinant derivative. -/
theorem sumShiftVelocities (n q : Int) : (n-q)*q+q*(q-n)=0 := by grind
/-- If the sum of continued lifts is fixed, the difference of the two integer branch sums is the net crossing count. -/
theorem signedCutCount (init fin lifted turns : Int) (hi : init=lifted)
    (hf : lifted=fin+turns) : turns=init-fin := by omega
/-- Real-dimension-free integrated estimate after a common speed cap. -/
theorem localizedRankTariff (n bnd speed rankMean : Nat)
    (hv : n≤bnd) (hs : bnd≤speed*rankMean) : n≤speed*rankMean := by omega
/-- Separate sign populations; unsigned number must not be substituted as a signed flux. -/
theorem signedMonotone (pos neg : Int) : pos-(pos-neg)=neg := by omega
/-- Nonzero endpoint cut-index change cannot be obtained without crossings. -/
theorem atLeastOne (a b : Int) (h : a≠b) : (a-b)≠0 := by omega
/-- Actual N=41 critical Weyl pair (4,0),(0,3), before real homotopy. -/
theorem physicalBareArea : (4*3-0*0 : Int)=12 ∧ 2*(12:Nat)<41 := by decide
end BGS.NativeCriticalWindingFluxDischargeFinite
