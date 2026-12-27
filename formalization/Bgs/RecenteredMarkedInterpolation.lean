import Std

/-! Fourier arithmetic, sampling and coefficient budgets only, not a Lean
proof of the analytic approximation, BGS, or the native canonical limit. -/
namespace Bgs.RecenteredMarkedInterpolation

/-- The noncommuting word polynomial still fits the one-dimensional sampling band. -/
theorem word_band (N q L : Nat) (hN : 0 < N) (hq : 0 < q) (hL : 10000*L ≤ N) :
    32*(288*L*q) < N*q := by
  have t : 32*(288*L) < N := by omega
  simpa only [Nat.mul_assoc] using Nat.mul_lt_mul_of_pos_right t hq

/-- Doubling a support interval for an absolute square does not cross the reserve. -/
theorem squared_band (n K r : Int) (hK : 32*K < n) (hl : -2*K ≤ r) (hu : r ≤ 2*K) :
    -n < 16*r ∧ 16*r < n := by omega

/-- A high-pass carrier plus a true low-frequency observable cannot alias to zero. -/
theorem highpass_plus_observable (n k r : Int) (hn : 0 < n)
    (hl : n ≤ 4*k) (hu : 4*k ≤ 3*n) (h1 : -n < 16*r) (h2 : 16*r < n) :
    0 < k+r ∧ k+r < n := by omega

/-- Two-sided listed stencil indices cannot represent nonzero multiples of q. -/
theorem nonzero_small_not_multiple (q j : Int) (hq : 0 < q) (h1 : -q < j)
    (h2 : j < q) (hj : j ≠ 0) : ¬ q ∣ j := by
  intro h
  obtain ⟨k, rfl⟩ := h
  rcases Int.lt_trichotomy k 0 with hk | hk | hk
  · have hh : q*k ≤ q*(-1) := Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
    omega
  · simp [hk] at hj
  · have hh : q*1 ≤ q*k := Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
    omega

/-- Integer tail estimate at 64s: the unsquared Dirichlet ratio is at most 1/2. -/
theorem local_tail (n s K j : Nat) (hk : n ≤ 64*s*K) (hj : 64*s ≤ j) :
    n ≤ j*K := Nat.le_trans hk (Nat.mul_le_mul_right K hj)

end Bgs.RecenteredMarkedInterpolation

#print axioms Bgs.RecenteredMarkedInterpolation.word_band
#print axioms Bgs.RecenteredMarkedInterpolation.squared_band
#print axioms Bgs.RecenteredMarkedInterpolation.highpass_plus_observable
#print axioms Bgs.RecenteredMarkedInterpolation.nonzero_small_not_multiple
#print axioms Bgs.RecenteredMarkedInterpolation.local_tail
