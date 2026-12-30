import Mathlib.Tactic

/-! Exact Casimir and exterior-signature arithmetic above Heisenberg.
The determinant identity, Haar inner product and analytic heat evolution
are proved outside Lean. -/
namespace Bgs.NativeHighClockTwoParticleHoleHeatFinite

theorem casimir_two_moves (j k m c : ℚ) :
    ((j+m-c)^2+(k-m-c)^2-(j-c)^2-(k-c)^2)/2=m*(m+j-k) := by ring

theorem both_outside (N m j k : ℤ)
    (hm : N≤m) (hj : 0≤j ∧ j<N) (hk : 0≤k ∧ k<N) :
    N≤j+m ∧ k-m≤-1 := by constructor <;> omega

theorem rate_bounds (N m j k : ℚ)
    (hN : 0<N) (hm : 0≤m)
    (hj : 0≤j ∧ j≤N-1) (hk : 0≤k ∧ k≤N-1) :
    m*(m-N+1)/N ≤ m*(m+j-k)/N ∧ m*(m+j-k)/N ≤ m*(m+N-1)/N := by
  constructor
  · apply (div_le_div_iff_of_pos_right hN).2
    exact mul_le_mul_of_nonneg_left (by linarith [hj.1,hk.2]) hm
  · apply (div_le_div_iff_of_pos_right hN).2
    exact mul_le_mul_of_nonneg_left (by linarith [hj.2,hk.1]) hm

theorem swapped_signature (m n j k : ℤ) (h : j+m=k+n) :
    n-m=j-k ∧ k-m=j-n := by constructor <;> omega

theorem swapped_rates (m n j k : ℚ) (h : n-m=j-k) :
    m*(m+j-k)=m*n ∧ n*(n+k-j)=m*n := by
  constructor <;> nlinarith [congrArg (fun x : ℚ=>m*x) h,
                              congrArg (fun x : ℚ=>n*x) h]

theorem canonical_fast_gap (N m : ℚ) (hN : 0<N) (hm : 5*N/4≤m) :
    5*N/16≤m*(m-N+1)/N := by
  apply (le_div_iff₀ hN).2
  have h1 : 0≤m-5*N/4 := by linarith
  have h2 : 0≤m-N+1 := by linarith
  have h3 := mul_nonneg h1 h2
  nlinarith [mul_nonneg (by linarith : 0≤m-5*N/4) (by linarith : 0≤N)]

#print axioms casimir_two_moves
#print axioms both_outside
#print axioms rate_bounds
#print axioms swapped_signature
#print axioms swapped_rates
#print axioms canonical_fast_gap
end Bgs.NativeHighClockTwoParticleHoleHeatFinite
