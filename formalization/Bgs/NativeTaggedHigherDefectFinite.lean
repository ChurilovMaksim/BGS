import Lean

/-! Finite tagged-overlap count and local spaced-reserve power inequalities.
No vague convergence, spectral prefix synthesis or asymptotic cone proved here. -/
namespace NativeTaggedHigherDefectFinite

theorem overlap_nonnegative (T span : Nat) (h : span ≤ 2*T) :
    2*T-span + span = 2*T := by omega

theorem tag_offset_distance (T x : Int) (h : -T≤x) (h' : x≤T) :
    -T≤ -x ∧ -x≤T := by omega

theorem count_two_pow (k : Nat) (hk : k≥1) :
    2^k = 2*(2^(k-1)) := by
  obtain ⟨j,rfl⟩ : ∃ j, k=j+1 := ⟨k-1, by omega⟩
  simp [Nat.pow_succ, Nat.mul_comm]

theorem spaced_reserve_bound (k n : Nat) (hk : k≥1) (hn : n≤2) :
    n^k ≤ 2^(k-1)*n := by
  have hc : n=0 ∨ n=1 ∨ n=2 := by omega
  rcases hc with h|h|h
  · subst n
    have hh : k≠0 := by omega
    simp [hh]
  · subst n
    simp only [Nat.one_pow, Nat.mul_one]
    have hp : 0 < 2^(k-1) := Nat.pow_pos (by decide)
    omega
  · subst n
    rw [count_two_pow k hk, Nat.mul_comm]
    exact Nat.le_refl _
#print axioms overlap_nonnegative
#print axioms tag_offset_distance
#print axioms count_two_pow
#print axioms spaced_reserve_bound
end NativeTaggedHigherDefectFinite
