import Lean

/-! Elementary exact inertia-count and cleared canonical-budget kernels.
The analytic spectral-count and native phase-family arguments are in the
companion proof; no complete BGS formalization is claimed. -/
namespace Bgs.NativeStaticBareCombCanonicalFinite

theorem intervalRank (p q x y : Int)
    (hx1 : -p ≤ x) (hx2 : x ≤ q) (hy1 : -p ≤ y) (hy2 : y ≤ q) :
    -(p+q) ≤ x-y ∧ x-y ≤ p+q := by omega

theorem intervalRankBound (p q d x y : Int)
    (h : p+q≤d) (hx1 : -p ≤ x) (hx2 : x ≤ q)
    (hy1 : -p ≤ y) (hy2 : y ≤ q) :
    -d ≤ x-y ∧ x-y ≤ d := by omega

theorem centeredStationaryBudget (q d s inner tail value : Rat)
    (h : value ≥ (q-d)*s-inner-tail) (hi : inner≤2*d*s) :
    value ≥ (q-3*d)*s-tail := by grind

theorem pairedTailBudget (q d a b t x : Rat)
    (h1 : a≤q+d) (h2 : b≤d) (h : x=2*(a+b)*t) (ht : 0≤t) :
    x≤2*(q+2*d)*t := by
  have ha : a+b≤q+2*d := by grind
  have hm := Rat.mul_le_mul_of_nonneg_right ha ht
  grind

theorem integralCleared : (42 : Int)*8=336 := by decide

theorem lowerCleared :
    (72*5043*10 : Int)-33280*5*10 > 77*5*5043 := by decide

end Bgs.NativeStaticBareCombCanonicalFinite
#print axioms Bgs.NativeStaticBareCombCanonicalFinite.intervalRank
#print axioms Bgs.NativeStaticBareCombCanonicalFinite.intervalRankBound
#print axioms Bgs.NativeStaticBareCombCanonicalFinite.centeredStationaryBudget
#print axioms Bgs.NativeStaticBareCombCanonicalFinite.pairedTailBudget
#print axioms Bgs.NativeStaticBareCombCanonicalFinite.integralCleared
#print axioms Bgs.NativeStaticBareCombCanonicalFinite.lowerCleared
