import Std
namespace EquilibriumRibbonFinite
-- Numerical bounds only, not the physical ribbon geometry.
theorem two_wave : (1970000 : Nat) > 1940000 + 25127 := by decide
theorem strip_one_wave : (985000 : Nat) + 50000 > 1030000 + 1760 := by decide
theorem phase_tail : (985 : Nat)*9999999 > 400*19999999 := by decide
theorem mixed_ratio : (985 : Nat)*1001 < 500*(1000+985) := by decide
#print axioms two_wave
#print axioms strip_one_wave
#print axioms phase_tail
#print axioms mixed_ratio
end EquilibriumRibbonFinite
