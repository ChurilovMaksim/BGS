import Mathlib
namespace Bgs.DegreeZeroGuard

theorem phase_exponent (e j s : Nat) (hs : 2*j+2+s ≤ e) :
    e ≤ (e-j-1) + (e-j-1-s) := by omega

-- Local CRT phase divisibility is the previous inequality, with s measuring
-- the loss of the inverse. The following exact identities are the pairwise
-- adjugate step giving the period of a nonzero low Weyl label.
theorem adjugate_first (a b x y u v : Int) :
    v*(a*x+b*y)-y*(a*u+b*v) = a*(x*v-y*u) := by
  grind

theorem adjugate_second (a b x y u v : Int) :
    x*(a*u+b*v)-u*(a*x+b*y) = b*(x*v-y*u) := by
  grind

theorem orbit_divisibility (n a b x y u v : Int)
    (h : n ∣ a*x + b*y) (k : n ∣ a*u + b*v) :
    n ∣ a*(x*v-y*u) ∧ n ∣ b*(x*v-y*u) := by
  obtain ⟨r, hr⟩ := h
  obtain ⟨s, hs⟩ := k
  constructor
  · refine ⟨v*r-y*s, ?_⟩
    rw [← adjugate_first a b x y u v, hr, hs]
    grind
  · refine ⟨x*s-u*r, ?_⟩
    rw [← adjugate_second a b x y u v, hr, hs]
    grind

theorem seven_calibration :
    (1-(1:Rat)/49) *
      (((56:Rat)/9)/(1-(1:Rat)/7) - ((32:Rat)/7)/(1-(1:Rat)/343)
        + (-440+(280:Rat)/(7^4))/(441*(1-(1:Rat)/(7^8)))) =
      (187432:Rat)/114095 := by
  norm_num

end Bgs.DegreeZeroGuard

#print axioms Bgs.DegreeZeroGuard.seven_calibration
