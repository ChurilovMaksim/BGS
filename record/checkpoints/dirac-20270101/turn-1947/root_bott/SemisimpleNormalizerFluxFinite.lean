import Std

namespace Bgs.SemisimpleNormalizerFluxFinite

-- Only arithmetic constituents of the tensor and integer-flux argument.

theorem moved_cycle_bound (d l : Nat) (hd : 0 < d) (hl : 2 ≤ l) :
    d^l ≤ d^((l-1)+(l-1)) := by
  apply Nat.pow_le_pow_right hd
  omega

theorem spectator_square_pair (u v : Nat) (hu : 2 ≤ u) (hv : 2 ≤ v) :
    u*u+v*v ≤ (u*v)*(u*v) := by
  have hu2 : 2 ≤ u*u := by
    have := Nat.mul_le_mul hu hu
    omega
  have hv2 : 2 ≤ v*v := by
    have := Nat.mul_le_mul hv hv
    omega
  have h1 : (u*u)*2 ≤ (u*u)*(v*v) := Nat.mul_le_mul_left (u*u) hv2
  have h2' : 2*(v*v) ≤ (u*u)*(v*v) := Nat.mul_le_mul_right (v*v) hu2
  have h3 : u*u+v*v ≤ (u*u)*(v*v) := by omega
  simpa [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm] using h3

theorem unbalanced_spectator_zero (r b : Int) (h : 0 ≤ r) (hr : r < 1)
    (hb : -r ≤ b ∧ b ≤ r) : b = 0 := by omega

theorem interval_flux_count_separation (s L m n e : Int)
    (hL : 1 ≤ L) (hmn : m ≤ n) (hm : -e ≤ m*L-s ∧ m*L-s ≤ e)
    (hn : -e ≤ n*L-s ∧ n*L-s ≤ e) : n-m ≤ 2*e := by
  have h := Int.mul_le_mul_of_nonneg_left hL (show 0 ≤ n-m by omega)
  simp [Int.sub_mul] at h
  omega

end Bgs.SemisimpleNormalizerFluxFinite
