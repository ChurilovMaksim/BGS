import Lean
set_option warningAsError true
namespace SineBetaAttractiveHeatClusterFinite

-- Twice the exponent in sqrt(s) is the common-coordinate volume and
-- one power per Vandermonde pair. Use a for k-1 (thus k=a+1).
theorem cluster_power (a beta : Nat) :
    2*a + beta*a*(a+1) = a*(2+beta*(a+1)) := by grind

theorem pair_power (beta : Nat) :
    2*1 + beta*1*(1+1) = 2*(beta+1) := by omega

theorem sine_two_pair_power :
    2*1 + 2*1*(1+1) = 6 := by decide

-- Multiplying by imaginary depth sqrt(s) adds one power in sqrt(s).
theorem mahler_pair_power (beta : Nat) :
    2*(beta+1) + 2 = 2*(beta+2) := by omega

-- For a close pair whose scaled half-gap d is <=a<1, v^2+1-d^2
-- is strictly positive for every real v. Here the exact rational
-- denominator of d is represented by b>0.
theorem pair_local_positive (a b v : Int) (ha : 0 ≤ a) (hab : a < b) :
    0 < v*v + b*b - a*a := by
  have h1 : 0 < b-a := by omega
  have h2 : 0 < b+a := by omega
  have hp := Int.mul_pos h1 h2
  have hv' : 0 ≤ v*v := by
    by_cases h : 0 ≤ v
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  grind

end SineBetaAttractiveHeatClusterFinite
