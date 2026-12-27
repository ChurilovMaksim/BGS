import Mathlib

/-! Exact algebraic constituents of FM-005--007.
Not a formalization of the Jacobi spectral theorem, pressure, Egorov or local statistics. -/
namespace Bgs.Fm005007Algebra

/-- Zero initial data force zero for a nondegenerate second-order recurrence. -/
theorem recurrence_zero {F : Type*} [Field F] (a b c x : ℕ → F)
    (hb : ∀ n, b n ≠ 0)
    (h : ∀ n, b n * x (n+2) = a n * x (n+1) + c n * x n)
    (h₀ : x 0 = 0) (h₁ : x 1 = 0) : ∀ n, x n = 0 := by
  have aux : ∀ n, x n = 0 ∧ x (n+1) = 0 := by
    intro n
    induction n with
    | zero => exact ⟨h₀, h₁⟩
    | succ n ih =>
      refine ⟨ih.2, ?_⟩
      have hz : b n * x (n+2) = 0 := by
        rw [h n, ih.1, ih.2]
        simp
      exact (mul_eq_zero.mp hz).resolve_left (hb n)
  exact fun n => (aux n).1

theorem symbol_variance :
    (33 : ℚ)/80 + ((15 : ℚ)/16)/10000 + ((9 : ℚ)/4)/20000
      = (66033 : ℚ)/160000 := by norm_num

/-- The quadratic form of FM-006 is invariant under every dual cat iterate. -/
theorem dual_form (k l : ℤ) :
    4*(3*k+2*l)^2-2*(4*k+3*l)^2 = 4*k^2-2*l^2 := by ring

theorem positive_cone (k l : ℤ) (hk : 0 < k) (hl : 0 < l) :
    0 < 3*k+2*l ∧ l < 4*k+3*l := by omega

theorem negative_cone (k l : ℤ) (hk : k < 0) (hl : l < 0) :
    3*k+2*l < 0 ∧ 4*k+3*l < l := by omega

theorem pressure_variance :
    (313386243 : ℚ)/20000 + 2*(-(7 : ℚ)/500000) =
      (7834656061 : ℚ)/500000 := by norm_num

/-- Nearest-integer residual in units 1/7 depends only on N modulo seven. -/
def residual (j n : ℕ) : ℤ := 7 * (↑((j*n+3)/7) : ℤ) - (↑(j*n) : ℤ)

/-- All nonzero residues have the same squared sum; this is the seven-case
finite ingredient, not yet a theorem connecting arbitrary N to its residue. -/
theorem seven_residual_square :
    ∀ n : Fin 7, n.val ≠ 0 →
      (∑ j : Fin 7, (residual j.val n.val)^2) = 28 := by decide

theorem seven_residual_cap :
    ∀ n j : Fin 7, |residual j.val n.val| ≤ 3 := by decide

theorem nuclear_coefficient :
    (2 : ℚ)*196/200*(4/7) = 28/25 := by norm_num

theorem operator_coefficient :
    (196 : ℚ)/200*(3/7)^2 = 9/50 := by norm_num

end Bgs.Fm005007Algebra
