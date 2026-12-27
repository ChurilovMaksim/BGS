import Std.Tactic

/-! Exact integer identities used by spectral-power comparators. No claim
that this kernel formalizes density of native powers or Galois fields. -/
namespace Bgs.SpectralPowerComparatorFinite

theorem chargeDifference (k a b : Int) (hk : k ≠ 0) (hab : a ≠ b) :
    k*a ≠ k*b := by
  intro h
  have hh : k*(a-b)=0 := by grind
  have h0 := Int.mul_eq_zero.mp hh
  rcases h0 with h0 | h0
  · exact hk h0
  · exact hab (by omega)

theorem progression (q ell : Nat) (hq : 1 < q) :
    (1+q*ell) % q = 1 := by
  rw [Nat.add_mod]
  simp [Nat.mod_eq_of_lt hq]

theorem determinantPhaseExponent (N k : Int) :
    (1-k)*N+k*N=N := by grind

#print axioms chargeDifference
#print axioms progression
#print axioms determinantPhaseExponent
end Bgs.SpectralPowerComparatorFinite
