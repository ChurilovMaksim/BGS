import Mathlib.Tactic

/-! Exact finite arithmetic kernels for the density-one pair collapse and
literal composite band excess. Analytic transport, matrix comparison,
number theoretic density input, sieve replay and the fixed-map limit are outside
this Lean module. -/
namespace Bgs.NativeDensityOnePairCollapseFinite

theorem four_prime_period_ratio :
    (4/3 : Rat)*(6/5)*(8/7)*(12/11)/8 < 1/4 := by norm_num

theorem exact_period_barrier : 6^100 < (10 : Nat)^78 := by norm_num

theorem first_term_margin : (6/5 : Rat)^2*12/101 < (415/1000)^2 := by norm_num

theorem second_term_margin :
    (6/5 : Rat)^4*4*10^40*(1/10^40)^2 < (1/1000)^2 := by norm_num

theorem scalar_trace_margin :
    1-(1/2 : Rat)*((7/4)*(416/1000))^2 > 735/1000 := by norm_num

theorem peak_energy_margin : 8*(735/1000 : Rat)^2 > 430/100 := by norm_num

/-- The two consecutive scalar clocks bracketing the weight peak give a
quadratic excess over the value at the midpoint. Both are in the band when
R ≤ 1/4 and the offset x is in [0,R]. -/
theorem peak_two_clock_identity (x R : Rat) :
    16*(1-4*x)^2 + 16*(1-4*(R-x))^2 - 32*(1-2*R)^2 =
      128*(2*x-R)^2 := by grind

/-- A single atom in the pair measure contributes the full triangular height. -/
theorem paired_window (a b L : Rat) (h : a=b+L) : a-b=L := by grind

#print axioms four_prime_period_ratio
#print axioms exact_period_barrier
#print axioms first_term_margin
#print axioms second_term_margin
#print axioms scalar_trace_margin
#print axioms peak_energy_margin
#print axioms peak_two_clock_identity
#print axioms paired_window
end Bgs.NativeDensityOnePairCollapseFinite
