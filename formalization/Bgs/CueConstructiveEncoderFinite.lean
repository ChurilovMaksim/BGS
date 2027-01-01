import Std
/-! Exact elementary kernels of the CUE template upper bound. Does not
formalize CUE covariance, Wasserstein matching, or the information theorem. -/
namespace Bgs.CueConstructiveEncoderFinite

-- If the continuous expected count at the prefix is p / L, the midpoint
-- convention rounds it half-up; a half-open convention only changes ties.
def halfUp (p L : Nat) := (2*p+L)/(2*L)

theorem halfUpTwoSided (p L : Nat) (hL : 0 < L) :
    halfUp p L * (2*L) ≤ 2*p + L ∧ 2*p ≤ halfUp p L * (2*L) + L := by
  unfold halfUp
  have h := Nat.div_add_mod' (2*p+L) (2*L)
  have hr := Nat.mod_lt (2*p+L) (show 0 < 2*L by omega)
  omega

-- Number of weak compositions of n into m+1 labelled boxes.
-- At n+1 and m+2 split according as the last box is empty or nonempty;
-- decrement its first particle in the second case.
def count : Nat → Nat → Nat
  | 0, _ => 1
  | _+1, 0 => 1
  | n+1, m+1 => count (n+1) m + count n (m+1)
termination_by n m => n + m

-- Ordinary Pascal coefficients, defined here without a mathlib dependency.
def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _+1 => 0
  | n+1, k+1 => binom n k + binom n (k+1)

theorem binomAbove (n k : Nat) (h : n < k) : binom n k = 0 := by
  induction n generalizing k with
  | zero => cases k with
            | zero => omega
            | succ k => rfl
  | succ n ih =>
    cases k with
    | zero => omega
    | succ k => simp only [binom, ih k (by omega), ih (k+1) (by omega), Nat.zero_add]

theorem binomDiagonal (n : Nat) : binom n n = 1 := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [binom, ih, binomAbove n (n+1) (by omega), Nat.add_zero]

theorem countPascal (n m : Nat) : count n m = binom (n+m) n := by
  induction n generalizing m with
  | zero => simp [count, binom]
  | succ n ih =>
    induction m with
    | zero => simpa [count] using (binomDiagonal (n+1)).symm
    | succ m ihm =>
      have h : count (n+1) (m+1) = count (n+1) m + count n (m+1) := by rw [count]
      rw [h, ihm, ih]
      have a : n+1+m = n+m+1 := by omega
      have b : n+(m+1) = n+m+1 := by omega
      have c : n+1+(m+1) = (n+m+1)+1 := by omega
      rw [a,b,c,binom]
      exact Nat.add_comm _ _

end Bgs.CueConstructiveEncoderFinite
