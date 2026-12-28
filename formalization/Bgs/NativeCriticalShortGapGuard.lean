import Std
namespace Bgs.NativeCriticalShortGapGuard

-- Rational constant checks only. The Clark / Poisson argument remains analytic.
theorem medium_chord_constant :
    (1 : Rat)/2 * (2 - (129/128)*(1/2)) > 10/16 ∧
    (2 : Rat) - 129/128 > 10/16 ∧
    (2 : Rat) - 129/256 = 383/256 ∧
    (7 : Rat)*(383/256)>10 := by grind

theorem short_gap_integral_constant :
    (2 : Rat)*(1/4)*(1+10*(1/4)^2)=13/16 ∧ (13 : Rat)/16<1 := by grind

theorem medium_shell_pointwise_constant :
    (1 : Rat)/2 + 40/(1/2)=161/2 ∧
    (64 : Rat) + 40/64<161/2 ∧
    (3 : Rat)/161>1/54 ∧
    (3 : Rat)/2>0 ∧ ((3 : Rat)/2)^2>4*(1/2) := by grind

theorem medium_chord_factor (l : Rat) :
    l*(2-(129/128)*l)
      = (383/512)+(250/512)*(l-1/2)+(129/128)*(l-1/2)*(1-l) := by grind

theorem medium_shell_factor (l : Rat) :
    l^2-(161/2)*l+40=(l-1/2)*(l-80) := by grind

end Bgs.NativeCriticalShortGapGuard

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.NativeCriticalShortGapGuard.medium_chord_constant
#print axioms Bgs.NativeCriticalShortGapGuard.short_gap_integral_constant
#print axioms Bgs.NativeCriticalShortGapGuard.medium_shell_pointwise_constant
#print axioms Bgs.NativeCriticalShortGapGuard.medium_chord_factor
#print axioms Bgs.NativeCriticalShortGapGuard.medium_shell_factor
