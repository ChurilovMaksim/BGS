import Std
import Std.Tactic

/-! Narrow exact integer kernels for the finite kinetic-time tiling and
balanced-entry exponent in the native Heisenberg strong growing-genus law.
This does not formalize weighted operator power bounds, orbit phases, Haar
integration, real exponentials, limiting estimates or Nissim's graph theorem. -/
namespace Bgs.HeisenbergStrongGrowingGenusFinite

/-- Integer division: the true full block count has less than one block of
remainder, including the zero-full-block case. -/
theorem blockTiling (m b : Nat) (hb : 0 < b) :
    m = (m/b)*b + m%b ∧ m%b < b ∧ m < (m/b+1)*b := by
  have hdiv := Nat.mod_add_div m b
  have hmod := Nat.mod_lt m hb
  have hsum : m = (m/b)*b + m%b := by
    simpa [Nat.add_comm, Nat.mul_comm] using hdiv.symm
  refine ⟨hsum, hmod, ?_⟩
  calc
    m = (m/b)*b + m%b := hsum
    _ < (m/b)*b + b := Nat.add_lt_add_left hmod _
    _ = (m/b+1)*b := by simp [Nat.add_mul]

/-- A positive integer proxy for the sufficient weak-kick condition
u (X r^4)^4 <= N, which encodes a diverging margin u in the asymptotic.
The degree condition follows without separately postulating it. -/
theorem degreeMargin (u X r N : Nat) (hX : 1 ≤ X) (h : u*(X*r^4)^4 ≤ N) :
    u*r^16 ≤ N := by
  have hx := Nat.mul_le_mul_right (r^4) hX
  have hp := Nat.pow_le_pow_left hx 4
  have hr : r^16 ≤ (X*r^4)^4 := by
    calc
      r^16 = (r^4)^4 := by grind
      _ = (1*r^4)^4 := by simp
      _ ≤ (X*r^4)^4 := hp
  exact Nat.le_trans (Nat.mul_le_mul_left u hr) h

/-- Exact factorization used to bound the squared cubic Taylor error. -/
theorem cubicTaylorFactor (X r : Nat) :
    X*r^6 = (X*r^4)*r^2 := by grind

/-- A permutation length may be at most r−1. Clearing the signed leading
entry scale and an optional genus G costs at most N^(2r−1+2G). -/
theorem genusExponent (r ell G : Nat) (hr : 1 ≤ r) (hell : ell < r) :
    r+ell+2*G ≤ 2*r-1+2*G := by omega

theorem genusDimensionExponent (r G : Nat) :
    2*r+2*G = 2*(r+G) := by omega

#print axioms blockTiling
#print axioms degreeMargin
#print axioms cubicTaylorFactor
#print axioms genusExponent
#print axioms genusDimensionExponent
end Bgs.HeisenbergStrongGrowingGenusFinite
