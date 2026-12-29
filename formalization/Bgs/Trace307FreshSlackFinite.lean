import Lean
/-! Denominator-cleared integer arithmetic for the fresh scalar/digit slack.
No certification of vectors, matrix chain, historical data, or all-Arb spectra. -/
namespace Trace307FreshSlackFinite
/-- (5/4)*5.879e-14 + 2*(22/7)*30*1e-23 < 1e-13. -/
theorem additive_angle_margin :
  (5 : Nat)*5879*7*10^6 + 1320*4 < 28*10^10 := by decide
/-- 2*(22/7)*30*1e-23 < 1.9e-21. -/
theorem coefficient_extra : (1320 : Nat) < 19*7*10 := by decide
/-- 28*(1+1e-11)*2.3e-11 < 6.45e-10. -/
theorem conditional_old_tolerance :
  (28 : Nat)*(10^11+1)*23 < 645*10^11 := by decide
/-- Outward decimal 5.14474343568011e-7 < 5.14476e-7. -/
theorem improved_pass :
  (514474343568011 : Nat) < 514476*10^9 := by decide
/-- Outward decimal 5.14450563644552e-7 < 5.14476e-7. -/
theorem tighter_conditional_upper :
  (514450563644552 : Nat) < 514476*10^9 := by decide
/-- 1.8e-9 tolerance bound crosses cap (not a mathematical counterexample). -/
theorem loose_budget_exceeds_cap :
  (514476597601224 : Nat) > 514476*10^9 := by decide
#print axioms additive_angle_margin
#print axioms coefficient_extra
#print axioms conditional_old_tolerance
#print axioms improved_pass
#print axioms tighter_conditional_upper
#print axioms loose_budget_exceeds_cap
end Trace307FreshSlackFinite
