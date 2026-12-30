import Mathlib.Tactic

/-! Finite rational dual and sign-mass kernels. The actual primitive ratio,
trace feedback, asymptotic errors and BGS law are not formalized. -/
namespace Bgs.NativeCanonicalSignedCalendarVariationFinite

theorem cap_switch : (63/41 : ℚ) + 35/164 = 7/4 ∧
  12*((63/41 : ℚ)/(35/164))^2 = 15552/25 ∧ (432 : ℚ) < 15552/25 := by norm_num

theorem strict_margin : (6857/2000 : ℚ) - 8/3 = 4571/6000 := by norm_num

theorem exact_floor : (4571/6000 : ℚ)/(15527/25) = 4571/3726480 := by norm_num

theorem exact_each_sign : (4571/6000 : ℚ)/(15552/25) = 4571/3732480 := by norm_num

/-- The actual net mismatch and same-band upper dual constraint imply the weighted floor. -/
theorem dual_compensation (p n v q e : ℚ)
    (hnet : v=8/3+p-n) (hdual : (15552/25)*n≥q-v-e)
    (hq : q≥6857/2000) : p+(15527/25)*n ≥ 4571/6000-e := by linarith

/-- Total variation on complete cells, not individual absolute amplitudes. -/
theorem mass_floor (p n e : ℚ) (hp : 0≤p)
    (h : p+(15527/25)*n ≥ 4571/6000-e) :
    (15527/25)*(p+n) ≥ 4571/6000-e := by linarith

/-- At the target net, the exact dual margin requires both signs. -/
theorem equal_sign_floor (p n : ℚ) (h : p=n)
    (hd : (15552/25)*n≥4571/6000) : p≥4571/3732480 ∧ n≥4571/3732480 := by
  constructor <;> linarith

#print axioms cap_switch
#print axioms strict_margin
#print axioms exact_floor
#print axioms exact_each_sign
#print axioms dual_compensation
#print axioms mass_floor
#print axioms equal_sign_floor
end Bgs.NativeCanonicalSignedCalendarVariationFinite
