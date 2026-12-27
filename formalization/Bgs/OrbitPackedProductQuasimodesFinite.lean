import Std.Tactic

/-! Exact finite arithmetic steps in the orbit-packed logarithmic quasimode
argument. These do not formalize Gaussian propagation, hyperbolicity, or
the infinite tower. In the first two lemmas x,y denote squared-site coordinates
for real or imaginary parts, not probability amplitudes after integration. -/
namespace Bgs.OrbitPackedProductQuasimodesFinite

theorem square_nonnegative (x : Rat) : 0≤x*x := by
  by_cases h : 0≤x
  · exact Rat.mul_nonneg h h
  · have hp : 0≤-x := by grind
    have hh := Rat.mul_nonneg hp hp
    grind

/-- Scalar component of the factor two off-diagonal energy bound. -/
theorem square_difference (x y : Rat) : (x-y)*(x-y) ≤ 2*(x*x+y*y) := by
  have hp := square_nonnegative (x+y)
  grind

/-- Aggregate independent weighted row and column budgets. -/
theorem row_column_energy (e r c d m : Rat)
    (hx : e≤2*(r+c)) (hr : r≤d*m) (hc : c≤d*m) : e≤4*d*m := by grind

/-- For orthonormal-product rows, deficits add rather than multiply. -/
theorem two_factor_deficit (x y : Rat) (hx : 0≤1-x) (hy : 0≤1-y) :
    1-x*y≤(1-x)+(1-y) := by
  have hp := Rat.mul_nonneg hx hy
  grind

/-- Encode disjoint sine pairs on the diagonal: the interchange acts by minus;
a scalar inner product fixed by the same interchange must vanish. -/
theorem opposite_character_disjoint (ip : Rat) (h : ip = -ip) : ip=0 := by grind

/-- The nonzero zero-boundary stages of two identical-clock sine tapes
have scalar overlap c^2, so the two-copy error is no more than twice each
squared one-copy error. -/
theorem two_copy_sine_budget (c : Rat) : 2-2*c*c ≤ 2*(2-2*c) := by
  have hp := square_nonnegative (1-c)
  grind

/-- Trace cancellation for an arbitrary common-phase pair of equal-length
tapes does not rely on their individual traces vanishing. -/
theorem diagonal_pair_trace (a b : List Rat) (h : a=b) :
    a.sum-b.sum=0 := by rw [h]; grind

/-- Product rank exponent after a near-Planck packing: the positive margin
is reserved for powers of the logarithm in the analytic application. -/
theorem exponent_slack (k eta eps : Rat) (h : 2*k*eta < eps) :
    k-eps < k*(1-2*eta) := by grind

/-- Greedy segment conflict accounting, with a square in the number of dates. -/
theorem all_date_card_budget (T K ball good : Nat)
    (h : good ≤ K*((T+1)*((T+1)*ball))) :
    good ≤ K*(T+1)^2*ball := by simpa [Nat.pow_two,Nat.mul_assoc] using h

#print axioms square_nonnegative
#print axioms square_difference
#print axioms row_column_energy
#print axioms two_factor_deficit
#print axioms opposite_character_disjoint
#print axioms two_copy_sine_budget
#print axioms diagonal_pair_trace
#print axioms exponent_slack
#print axioms all_date_card_budget
end Bgs.OrbitPackedProductQuasimodesFinite
