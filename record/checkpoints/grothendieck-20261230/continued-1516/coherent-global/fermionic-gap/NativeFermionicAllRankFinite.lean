import Mathlib

namespace Bgs.NativeFermionicAllRank

-- The exact up/down coefficient induction in the subset incidence proof.
theorem upDownCoefficient (N l r : ℤ) :
    r * (N - 2*l - r + 1) + (N - 2*(l+r)) =
      (r+1) * (N-2*l-r) := by ring

-- The Johnson complete-graph eigenvalue is at least half the level.
theorem johnsonHalf (N l : ℝ) (hN : 0 < N) (hl : 0 ≤ l)
    (h : 2*l ≤ N) : l/2 ≤ l*(N-l+1)/N := by
  apply (le_div_iff₀ hN).2
  have hp : 0 ≤ l*(N/2-l+1) := mul_nonneg hl (by linarith)
  nlinarith only [hp]

-- The commutator loss cancels its degree prefactor.
theorem gradedLoss (N l rho f q : ℝ) (hN : 0 < N) (hl : 0 < l)
    (h : l*(N-l+1)/N*f - 2*rho^2*l*f ≤ l*(f-q)) :
    q ≤ ((l-1)/N + 2*rho^2)*f := by
  have hrew : l * (((N-l+1)/N - 2*rho^2)*f) ≤ l*(f-q) := by
    convert h using 1 <;> ring
  have hdiv : ((N-l+1)/N - 2*rho^2)*f ≤ f-q :=
    le_of_mul_le_mul_left hrew hl
  have hid : (N-l+1)/N + (l-1)/N = 1 := by field_simp <;> ring
  have heq : ((N-l+1)/N - 2*rho^2)*f + ((l-1)/N + 2*rho^2)*f = f := by
    calc
      _ = (((N-l+1)/N)+((l-1)/N))*f := by ring
      _ = f := by rw [hid, one_mul]
  linarith

theorem pathLoss (l L f q : ℝ) (hl : 0 < l) (hL : 0 < L)
    (h : l*f ≤ 16*L^2*l*(f-q)) : q ≤ (1-(16*L^2)⁻¹)*f := by
  have h' : l*f ≤ l*(16*L^2*(f-q)) := by convert h using 1 <;> ring
  have hc : f ≤ 16*L^2*(f-q) := le_of_mul_le_mul_left h' hl
  have hp : 0 < 16*L^2 := by positivity
  have hd : f/(16*L^2) ≤ f-q := (div_le_iff₀ hp).2 (by simpa [mul_comm] using hc)
  rw [div_eq_mul_inv, mul_comm f] at hd
  nlinarith only [hd, show (1-(16*L^2)⁻¹)*f = f-(16*L^2)⁻¹*f by ring]

-- The rank-l hard-core comparison uses two separate lower losses.
theorem hardCoreLower (a b rho l : ℝ)
    (ha : -rho^2*l ≤ a) (hb : b ≤ rho^2*l) :
    -2*rho^2*l ≤ a-b := by linarith

-- Trace aggregation pays the total square budget, not the number of ranks.
theorem aggregateTrace {ι : Type*} (s : Finset ι) (x y : ι → ℝ)
    (c : ℝ) (h : ∀ i ∈ s, x i ≤ c*y i) :
    ∑ i ∈ s, x i ≤ c * ∑ i ∈ s, y i := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum h

#print axioms upDownCoefficient
#print axioms johnsonHalf
#print axioms gradedLoss
#print axioms pathLoss
#print axioms hardCoreLower
#print axioms aggregateTrace

end Bgs.NativeFermionicAllRank
