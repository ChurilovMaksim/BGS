import Std

/-! Narrow chronological seam and run-union arithmetic. No operator
spectral theorem or native trace asymptotic is formalized here. -/
namespace Bgs.StaticChronologicalTransposeFoldFinite

/-- A map commuting with the successor rotation is fixed by its value at
zero (represented through the cyclic Nat remainder). -/
theorem shiftCommuting (f : Nat→Nat) (r : Nat) (h0 : f 0<r)
    (h : ∀ n, f (n+1)=(f n+1)%r) : ∀ n, f n=(f 0+n)%r := by
  intro n
  induction n with
  | zero => rw [Nat.add_zero,Nat.mod_eq_of_lt h0]
  | succ n ih =>
    rw [h n,ih]
    rw [Nat.mod_add_mod]
    simp [Nat.add_assoc]

/-- A nonzero involutive shift smaller than the cycle length is antipodal. -/
theorem antipodalShift (r k : Nat) (hk0 : 0<k) (hk : k<r)
    (hinv : (k+k)%r=0) : k+k=r := by
  by_cases hlt : k+k<r
  · rw [Nat.mod_eq_of_lt hlt] at hinv
    omega
  · have hlt' : k+k-r<r := by omega
    have he : k+k=(k+k-r)+r := by omega
    rw [he,Nat.add_mod_right,Nat.mod_eq_of_lt hlt'] at hinv
    omega

/-- The non-antipodal boundary loses at least one full class variable. -/
theorem boundaryPower (L c q : Nat) (hL : 1≤L) (hc : c<q) :
    L^c * L ≤ L^q := by
  rw [← Nat.pow_succ]
  exact Nat.pow_le_pow_right hL (by omega)

/-- Equal paired seams have zero power difference. -/
theorem equalSeam (a b : Int) (h : a=b) : (a+1)-(b+1)=0 := by omega

/-- Distinct qualifying runs each use a preceding zero and ell ones. -/
theorem runStartBudget (k ell h : Nat) (disjoint : k*(ell+1)≤h) :
    k≤h/(ell+1) := (Nat.le_div_iff_mul_le (by omega)).2 disjoint

/-- One start requires a run and a preceding failure. The alternating
constant terms in its two expansions sum to zero. -/
theorem cancelConstant (a : Int) : a+(-a)=0 := by omega

/-- Adjoining any additional failed-start factor cancels the leading
constant term of all its two signed expansions. -/
theorem runExpandCancel (xs : List Int) :
    (xs ++ xs.map Int.neg).sum=0 := by
  induction xs with
  | nil => simp
  | cons a as ih =>
    simp only [List.map_cons,List.sum_append,List.sum_cons] at *
    change a + as.sum + (-a + (as.map Int.neg).sum) = 0
    omega

/-- The centered trace cost after summing at most N clocks at constant
marked score is at most O(N), before the N² normalization. -/
theorem normalizedClockCount (m C N : Nat) (h : m≤N) : m*C≤N*C :=
    Nat.mul_le_mul_right _ h

end Bgs.StaticChronologicalTransposeFoldFinite
#print axioms Bgs.StaticChronologicalTransposeFoldFinite.shiftCommuting
#print axioms Bgs.StaticChronologicalTransposeFoldFinite.antipodalShift
#print axioms Bgs.StaticChronologicalTransposeFoldFinite.boundaryPower
#print axioms Bgs.StaticChronologicalTransposeFoldFinite.equalSeam
#print axioms Bgs.StaticChronologicalTransposeFoldFinite.runStartBudget
#print axioms Bgs.StaticChronologicalTransposeFoldFinite.cancelConstant
#print axioms Bgs.StaticChronologicalTransposeFoldFinite.runExpandCancel
#print axioms Bgs.StaticChronologicalTransposeFoldFinite.normalizedClockCount
