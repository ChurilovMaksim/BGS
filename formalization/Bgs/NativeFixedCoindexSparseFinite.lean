import Std

/-! Finite combinatorics in the fixed-coindex residue and counting result.
This does not purport to formalize the dynamical estimates or the open limit. -/
namespace Bgs.NativeFixedCoindexSparseFinite

/-- The only two lifts of a prescribed residue in the difference of two
half-open unit intervals. Endpoint inequalities are strict. -/
theorem onlyTwoLifts (n r q : Int) (hn : 0<n) (hr : 0≤r ∧ r<n)
    (hl : -n<r+q*n) (hu : r+q*n<n) : q = -1 ∨ q = 0 := by
  by_cases hp : 1 ≤ q
  · have h := Int.mul_le_mul_of_nonneg_right hp (by omega : 0≤n)
    simp at h
    omega
  · by_cases hm : q ≤ -2
    · have h := Int.mul_le_mul_of_nonneg_right hm (by omega : 0≤n)
      omega
    · omega

/-- The four possible two-dimensional carries are injectively indexed. -/
theorem fourAddressInjective (a b c d : Int) (ha : -1≤a ∧ a≤0)
    (hc : -1≤c ∧ c≤0) (eq : (a+1)+2*(b+1)=(c+1)+2*(d+1)) : a=c ∧ b=d := by omega

theorem fourAddressRange (a b : Int) (ha : -1≤a ∧ a≤0)
    (hb : -1≤b ∧ b≤0) : 0≤(a+1)+2*(b+1) ∧ (a+1)+2*(b+1)<4 := by omega

/-- Pascal shell recursion: the last binary winding digit is either absent
or present. Here `ways` counts (not probabilities or signed coefficients). -/
def ways : Nat → Nat → Nat
  | 0, 0 => 1
  | 0, _+1 => 0
  | _+1, 0 => 1
  | h+1, j+1 => ways h (j+1) + ways h j

theorem emptyShell (h : Nat) : ways h 0 = 1 := by cases h <;> rfl

theorem singletonShell (h : Nat) : ways h 1 = h := by
  induction h with
  | zero => rfl
  | succ h ih =>
    change ways h 1 + ways h 0 = h+1
    rw [ih, emptyShell]

theorem outsideShell (h j : Nat) (hj : h<j) : ways h j=0 := by
  induction h generalizing j with
  | zero => cases j with
    | zero => omega
    | succ j => rfl
  | succ h ih => cases j with
    | zero => omega
    | succ j =>
      change ways h (j+1) + ways h j = 0
      rw [ih (j+1) (by omega), ih j (by omega)]

/-- Lower inclusion threshold of the exceptional strip under repeated windings. -/
theorem lowerStripScale (k h m j : Nat) (hm : m=k*h)
    (hj : h<j) (hk : 0<k) : m<k*j := by
  subst m
  exact Nat.mul_lt_mul_of_pos_left hj hk

/-- The upper edge must remain strict too. -/
theorem openStripPartition (j lo hi : Nat) : j≤lo ∨ (lo<j ∧ j<hi) ∨ hi≤j := by omega

end Bgs.NativeFixedCoindexSparseFinite
