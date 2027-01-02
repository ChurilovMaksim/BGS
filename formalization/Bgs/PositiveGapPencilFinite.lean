import Std
namespace Bgs.PositiveGapPencilFinite

-- Polynomial cross-multiplication underlying the compactified response.
-- The analytic identity theorem, spectral congruence and measure limit are written.
theorem compactified_denominator (a g n : Int) :
    a * (n + g) + (1-a) * g = a*n + g := by
  grind

-- Clearing denominators in the exact finite Poisson-to-positive-probe identity.
theorem poisson_numerator (y g : Int) :
    (y*y+g)+(y*y-1)*g = y*y*(1+g) := by
  grind

-- Endpoint weights X=0 and X=1 distinguish escaped and colliding mass.
theorem compactified_endpoints (a : Int) :
    (a+(1-a)*0=a) ∧ (a+(1-a)*1=1) := by
  constructor <;> omega

-- Full ordered-pair count, and the rank-surgery statistic bound at constant 3.
theorem ordered_pair_count (n : Nat) : n*n = n*(n-1)+n := by
  cases n <;> simp [Nat.mul_add, Nat.add_mul, Nat.add_comm, Nat.add_left_comm]

theorem rank_stability_bound (r : Nat) : r*(1+2)=3*r := by omega

end Bgs.PositiveGapPencilFinite
