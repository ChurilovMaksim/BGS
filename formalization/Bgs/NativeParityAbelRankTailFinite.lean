import Lean

/-! Exact finite arithmetic kernels for the native Abel rank-tail
uniform-integrability criterion. Origin integration, Radon measures,
uniform integrability and Euler asymptotic estimates remain analytic. -/
namespace Bgs.NativeParityAbelRankTailFinite

/-- 2H≤q implies q²≤4(q-H)², the integer lower bound for
the number of increasing pairs with rank at least H in a q-point window. -/
theorem rankTailCore (q h : Nat) (hq : 2*h≤q) :
    q*q≤(2*(q-h))*(2*(q-h)) := by
  have hh : q≤2*(q-h) := by omega
  exact Nat.mul_le_mul hh hh

/-- Enlarge a fixed observation window to width 2R: a pair of distance
at most R has forward overlap at least R, in integer length units. -/
theorem forwardOverlap (r d : Int) (hd : d≤r) : r≤2*r-d := by omega

/-- Each n²(1+n) Euler quadratic-readout error coefficient is bounded
by the terminal degree coefficient on 0≤n≤N. -/
theorem eulerCoefficientBudget (n N : Nat) (h : n≤N) :
    n*n*(1+n)≤N*N*(1+N) := by
  exact Nat.mul_le_mul (Nat.mul_le_mul h h) (by omega)

/-- The positive Abel factor at rank h≥H has exponent at least H−1. -/
theorem rankExponent (h H : Nat) (hh : H≤h) : H-1≤h-1 := by omega

end Bgs.NativeParityAbelRankTailFinite

#print axioms Bgs.NativeParityAbelRankTailFinite.rankTailCore
#print axioms Bgs.NativeParityAbelRankTailFinite.forwardOverlap
#print axioms Bgs.NativeParityAbelRankTailFinite.eulerCoefficientBudget
#print axioms Bgs.NativeParityAbelRankTailFinite.rankExponent
