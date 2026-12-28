import Lean

/-! Scoped finite transfer inequalities for the genuine weighted winding proof.
The analytic Gibbs cutoff, physical holonomy and asymptotic moment theorem
are not asserted in Lean here. -/
namespace Bgs.LocalWindingTaperFinite

def supRadius (a b : Int) : Nat := max a.natAbs b.natAbs

theorem supRadiusTranslation (a b c d : Int) :
    supRadius (a+c) (b+d) ≤ supRadius a b + supRadius c d := by
  unfold supRadius
  have h1 := Int.natAbs_add_le a c
  have h2 := Int.natAbs_add_le b d
  have h3 := Nat.le_max_left a.natAbs b.natAbs
  have h4 := Nat.le_max_right a.natAbs b.natAbs
  have h5 := Nat.le_max_left c.natAbs d.natAbs
  have h6 := Nat.le_max_right c.natAbs d.natAbs
  apply Nat.max_le.mpr
  constructor <;> omega

theorem relativeHighTailSplit (m z t e : Rat) (hm : 0 ≤ m)
    (hz : z ≤ (t*t+e)*m) (he : e ≤ t-t*t) :
    z ≤ t*m := by
  have hc : t*t+e ≤ t := by grind
  have ht := Rat.mul_le_mul_of_nonneg_right hc hm
  exact Rat.le_trans hz ht

theorem integrateTwoConditionalRatios (a b x y t wa wb : Rat)
    (ha : a ≤ t*x) (hb : b ≤ t*y)
    (h0 : 0 ≤ wa) (h1 : 0 ≤ wb) :
    wa*a+wb*b ≤ t*(wa*x+wb*y) := by
  have h2 := Rat.mul_le_mul_of_nonneg_left ha h0
  have h3 := Rat.mul_le_mul_of_nonneg_left hb h1
  grind

theorem tiltedEventDomination (z w p m e : Rat) (hz : z ≤ 1) (hw : 0 ≤ w)
    (hwp : w ≤ p) (hpm : p ≤ e*m) :
    w*z ≤ e*m := by
  have ht := Rat.mul_le_mul_of_nonneg_left hz hw
  grind

end Bgs.LocalWindingTaperFinite
