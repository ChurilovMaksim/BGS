import Std
/-! Finite multi-index support and elementary rank arithmetic. No external
paving theorem or asymptotic moment theorem is formalized here. -/
namespace Bgs.NativePolynomialClockPacketsFinite

theorem triple_support (m h u v : Int)
    (_hm : 0 ≤ m) (hh : -m ≤ h ∧ h ≤ m) (hu : -m ≤ u ∧ u ≤ m)
    (hv : -m ≤ v ∧ v ≤ m) : -3*m ≤ h+u-v ∧ h+u-v ≤ 3*m := by omega

theorem extended_synthesis (m t u : Int)
    (_hm : 0 ≤ m) (ht : 0 ≤ t ∧ t ≤ m) (hu : -m ≤ u ∧ u ≤ m) :
    -m ≤ t-u ∧ t-u ≤ 2*m := by omega

theorem translation_inj (a h k : Int) (e : h+a=k+a) : h=k := by omega

theorem discard_bound (r q rem : Nat) (h : rem<r) : q*rem≤q*r := by
  apply Nat.mul_le_mul_left
  omega

theorem score_combine (a b e : Nat) (h : a+b≤e) : a≤e ∧ b≤e := by omega

end Bgs.NativePolynomialClockPacketsFinite
#print axioms Bgs.NativePolynomialClockPacketsFinite.triple_support
#print axioms Bgs.NativePolynomialClockPacketsFinite.extended_synthesis
#print axioms Bgs.NativePolynomialClockPacketsFinite.translation_inj
#print axioms Bgs.NativePolynomialClockPacketsFinite.discard_bound
#print axioms Bgs.NativePolynomialClockPacketsFinite.score_combine
