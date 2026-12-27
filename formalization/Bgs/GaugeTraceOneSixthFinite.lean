import Std
import Std.Tactic

/-! Cleared-denominator arithmetic for the polylog-strength relative trace
companion. Not a formalization of gauge/trace/tilt analytic inequalities. -/
namespace Bgs.GaugeTraceOneSixthFinite

/-- γ=g/den<1/6 implies all four strict gauge exponents at X polylog. -/
theorem rawTraceExponents (g den : Nat) (h : 6*g<den) :
  18*g<3*den ∧ 4*g<den ∧ 6*g<den ∧ 28*g<5*den := by omega

theorem powerExample : 18*1<3*7 ∧ 4*1<7 ∧ 6*1<7 ∧ 28*1<5*7 := by decide

#print axioms rawTraceExponents
#print axioms powerExample
end Bgs.GaugeTraceOneSixthFinite
