import Std

namespace Bgs.NativeIntensityRankKacFinite

-- Finite algebraic count and paired coherence clock budget only. The actual
-- non-Archimedean rank proof and Lindemann--Weierstrass transfer are written.
theorem full_cyclic_dimension (N : Nat) : N*N-(N-N) = N*N := by simp

theorem subset_cyclic_dimension (N b : Nat) (hb : b ≤ N) (hN : 1 ≤ N) :
    N*N-(N-b) = N*N-N+b := by
  have hn : N ≤ N*N := by
    have h := Nat.mul_le_mul_left N hN
    simpa using h
  omega

theorem full_clock_mean_numerator (N k : Nat) :
    k*(N*N) = N*(k*N) := by ac_rfl

theorem stationary_contact_difference (N b : Nat) (hb : b ≤ N) :
    N-(N-b)=b := by omega

theorem strict_swap_rearrangement (a b m n : Int) (hab : a < b) (hmn : m<n) :
    a*m+b*n > a*n+b*m := by
  have h := Int.mul_pos (show 0 < b-a by omega) (show 0 < n-m by omega)
  simp [Int.sub_mul, Int.mul_sub] at h
  omega

end Bgs.NativeIntensityRankKacFinite
