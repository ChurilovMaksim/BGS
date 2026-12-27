import Std

/-! Exact finite arithmetic of the canonical resonant clock. The
root-rounding and analytic perturbation estimates are separate. -/
namespace Bgs.NearbySurgerySpikeFinite

theorem floorCenter (N : Nat) (h : N % 2 = 1) :
    2*((3*N)/2)+1=3*N := by omega

/-- At the rounded canonical center the denominator-cleared tent argument
is N-2 for odd N. -/
theorem tentNumerator (N : Nat) (h : N % 2 = 1) :
    N - 2*(3*N - 2*((3*N)/2)) = N-2 := by omega

/-- For N≥6 the exact single-clock contribution 16 (N-2)^2 / N^2
already exceeds 8/3. Positive denominators are cleared. -/
theorem peakExceedsPlateau (N : Nat) (hN : 6 ≤ N) :
    8*N^2 < 48*(N-2)^2 := by
  have h : 2*N ≤ 3*(N-2) := by omega
  have hs : (2*N)^2 ≤ (3*(N-2))^2 := Nat.pow_le_pow_left h 2
  rw [Nat.mul_pow, Nat.mul_pow] at hs
  have hc : (2 : Nat)^2 = 4 := by decide
  have hd : (3 : Nat)^2 = 9 := by decide
  rw [hc,hd] at hs
  have hp : 0 < N^2 := Nat.pow_pos (by omega)
  omega

#print axioms floorCenter
#print axioms tentNumerator
#print axioms peakExceedsPlateau
end Bgs.NearbySurgerySpikeFinite
