import Lean

/-! Exact finite endpoint, Voronoi, nuclear-budget and literal numerical
kernels. Min--max, transport and native asymptotic statements remain analytic. -/
namespace Bgs.PhysicalThirtyTwoCanonicalTransportFinite

theorem cross_tooth_budget (d e s cost : Rat) (h1 : 2*e ≤ s)
 (h2 : s ≤ d+e+cost) : e ≤ d+cost := by grind

theorem cell_no_three (a b c width : Rat) (h1 : width < 2*(b-a))
 (h2 : width < 2*(c-b)) (h3 : c-a ≤ width) : False := by grind

theorem pair_leftover_count (n k t b : Nat)
 (h : n-2*k ≤ t+2*b) : n ≤ t+2*b+2*k := by omega

theorem native_sector_count (u : Nat) : (41*u-5*u)/2=18*u := by omega

theorem mean_cost_exponent (x : Rat) : 2*(7*41*x)=574*x := by grind

theorem threshold_length_budget (x y b : Rat) (h : x+y ≤ b) (hy : 0 ≤ y) :
 x ≤ b := by grind

-- All rational inequalities below are in exact, positive-denominator
-- cross-multiplied natural-number form.
theorem native_fraction_lower : 877*41*10000 < 2000*(18*10000-41) := by decide
theorem native_mean_upper : 22*41*41*10000 < 206*10*(18*10000-41) := by decide
theorem native_cubic_small : 9*10^52*1000*206^3 < 877*10^60 := by decide
theorem native_cubic_middle : 4*10^26*1000*(206*6)^3 < 877*10^36 := by decide
theorem native_cubic_terminal : 10^5*1000*(206*965)^3 < 877*10^21 := by decide

theorem threshold_sector_32 : 30 ≤ 32 ∧ 29 < 30 ∧ 24 < 25 := by decide

end Bgs.PhysicalThirtyTwoCanonicalTransportFinite
