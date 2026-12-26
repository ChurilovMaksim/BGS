import Mathlib

/-! Finite algebraic guards only: not formalization of native holonomy,
Markov transfer asymptotic, determinant process or Sine law. -/
namespace Bgs.NativeBridgeDppFinite
open scoped BigOperators

theorem bridge_scalar_minorization (p h a c : ℝ)
    (hp : 0 ≤ p) (hh : 0 ≤ h) (ha : c ≤ a) :
    p*(1-h)*a ≤ p*a - p*h*c := by
  have hnon : 0 ≤ p*h*(a-c) := mul_nonneg (mul_nonneg hp hh) (sub_nonneg.mpr ha)
  nlinarith

theorem fejer_square_sum (n : ℕ) :
    6 * (∑ j ∈ Finset.range n, (j+1)^2) = n*(n+1)*(2*n+1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, Nat.mul_add, ih]
    ring

theorem strip_moment_difference (d : ℝ) :
    (2/3 : ℝ)*((1/2+d/2)^3-(1/2)^3-((1/2)^3-(1/2-d/2)^3)) = d^2/2 := by ring

theorem count_three_controls_two (n : ℝ) (hn : 3 ≤ n) :
    n*(n-1)/2-1 ≤ n*(n-1)*(n-2)/3 := by
  have hpos : 0 ≤ (n-3)*(n-2)*(2*n+1) := by
    apply mul_nonneg (mul_nonneg (sub_nonneg.mpr hn) (by linarith)) (by linarith)
  nlinarith only [hpos]

theorem flat_symbol_sharp_plateau (c : ℝ) :
    8*((1-c)^2/2) = (2*(1-c))^2 := by ring

#print axioms bridge_scalar_minorization
#print axioms fejer_square_sum
#print axioms strip_moment_difference
#print axioms count_three_controls_two
#print axioms flat_symbol_sharp_plateau
end Bgs.NativeBridgeDppFinite
