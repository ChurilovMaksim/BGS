import Std
/-! Narrow explicit-constant and tensor-evaluation arithmetic kernels. -/
namespace Bgs.NativeMultitimePlateauWienerTensorDualFinite

/-- 1/48 - 1/200 ≥ 1/400, after multiplying denominators. -/
theorem outerCircleMargin : (200*400 : Nat) - 48*400 ≥ 48*200 := by decide

/-- 2*(31/32)*(7/8) ≥ 1+1/200. -/
theorem innerCircleMargin : (2*31*7*200 : Nat) ≥ 32*8*201 := by decide

/-- Exact inside/outer evaluation budget of the dual witness. -/
theorem oneDateWitness (p q outside weightedOutside : Int)
    (hp : p=1) (hq : q=1) (ho : outside=0)
    (hw : weightedOutside=outside) :
    p+q-weightedOutside=2 := by omega

/-- Positive product factors can be bounded independently. -/
theorem productBudget (a b c d : Nat) (h1 : a≤c) (h2 : b≤d) :
    a*b≤c*d := Nat.mul_le_mul h1 h2

/-- Approximate evaluation deducts only the total signed-witness error. -/
theorem approximateDual (exact approx err : Int)
    (he : exact=1) (h : exact-approx≤err) :
    1-err≤approx := by omega

end Bgs.NativeMultitimePlateauWienerTensorDualFinite
#print axioms Bgs.NativeMultitimePlateauWienerTensorDualFinite.outerCircleMargin
#print axioms Bgs.NativeMultitimePlateauWienerTensorDualFinite.innerCircleMargin
#print axioms Bgs.NativeMultitimePlateauWienerTensorDualFinite.oneDateWitness
#print axioms Bgs.NativeMultitimePlateauWienerTensorDualFinite.productBudget
#print axioms Bgs.NativeMultitimePlateauWienerTensorDualFinite.approximateDual
