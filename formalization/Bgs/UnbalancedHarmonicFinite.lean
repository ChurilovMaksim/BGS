import Std
import Std.Tactic

/-! Scoped integer arithmetic of charge and proportional gap. Not a
formalization of ordinary Weyl group phases, analytic transfer or CLT. -/
namespace Bgs.UnbalancedHarmonicFinite

theorem chargePreserved (p q : Int) : (p-1)-(q-1)=p-q := by omega

theorem twiceMinimum (p q : Nat) : 2*min p q≤p+q := by omega

theorem gapMonotone (a l m : Int) (ha : 0≤a) (hm : 2*m≤l) : 2*a*m≤a*l := by
  have h := Int.mul_le_mul_of_nonneg_left hm ha
  calc
    2*a*m = a*(2*m) := by ac_rfl
    _≤a*l := h

theorem gapCleared (c a l m : Int) (ha : 0≤a) (hm : 2*m≤l) :
    c*l-2*a*m≥(c-a)*l := by
  have h := gapMonotone a l m ha hm
  rw [Int.sub_mul]
  omega

#print axioms chargePreserved
#print axioms twiceMinimum
#print axioms gapCleared
end Bgs.UnbalancedHarmonicFinite
