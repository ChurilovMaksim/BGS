import Mathlib

/-!
Finite algebra guards for max-radial ratio-free entropy and the
stationary P0 Cesaro lower bound. The analytic estimates and Weyl
Parseval identities supplying the inputs remain separate.
Uncompiled draft.
-/

open scoped BigOperators

namespace Bgs

/-- Uniform physical chart exponent q δ with q≤N^(1/3), ε≤1/100. -/
theorem max_radial_chart_margin :
    (1/3 : ℚ) - 1/2 + 1/100 = -(47/300) := by norm_num

/-- One large conditional row after the N temporal cost. -/
theorem max_radial_large_row_margin :
    (7/2 : ℚ) * (1/2-1/100)-1 = 143/200 := by norm_num

/-- The extra worst-case cycle length q≤N^(1/3) still leaves loss. -/
theorem max_radial_all_cycle_margin :
    (1/3 : ℚ) - 143/200 < -(3/8) := by norm_num

/-- Two large retained rows of gain N^(-3/5) pay the free center. -/
theorem max_radial_two_large_margin :
    (1 : ℚ) - 2*(3/5) = -(1/5) := by norm_num

/-- The large-q geometric estimate after replacing 8^(-q)
    by the weaker exp(-q), q≥4 log N. -/
theorem max_radial_large_cycle_center_margin :
    (1 : ℚ) + 1/3 - 4 = -(8/3) := by norm_num

/-- Cauchy's finite cardinality bound, used for both diagonal and
    offdiagonal squared-entry intensity arrays. -/
theorem stationary_finite_square_mass {ι : Type*}
    (s : Finset ι) (x : ι → ℝ) :
    (∑ i ∈ s, x i)^2 ≤ (s.card : ℝ) * (∑ i ∈ s, x i^2) := by
  exact sq_sum_le_card_mul_sum_sq (s := s) (f := x)

/-- Arithmetic after the two finite Cauchy inequalities.
    A excludes the a=0 diagonal contribution n^2.
    B is the full offdiagonal fourth-entry sum. -/
theorem stationary_p0_lower_of_cauchy (n A B : ℝ)
    (hn : 1 < n)
    (hA : (n^2-n)^2 ≤ (n^2-1)*A)
    (hB : (n^2*(n-1))^2 ≤ (n^2-1)*n*(n-1)*B) :
    3*n/(n+1) ≤ (n^2+A+B)/n^2 := by
  have hn0 : 0 < n := by linarith
  have hnm : 0 < n-1 := by linarith
  have hnp : 0 < n+1 := by linarith
  have hn2 : 0 < n^2 := by positivity
  have hdA : 0 < n^2-1 := by nlinarith [sq_nonneg (n-1)]
  have hdB : 0 < (n^2-1)*n*(n-1) :=
    mul_pos (mul_pos hdA hn0) hnm
  have hA' : n^2*(n-1)/(n+1) ≤ A := by
    calc
      n^2*(n-1)/(n+1) = (n^2-n)^2/(n^2-1) := by
        field_simp [hnp.ne', hdA.ne'] <;> ring
      _ ≤ A := (div_le_iff₀ hdA).2 (by nlinarith only [hA])
  have hB' : n^3/(n+1) ≤ B := by
    calc
      n^3/(n+1) = (n^2*(n-1))^2/((n^2-1)*n*(n-1)) := by
        field_simp [hnp.ne', hdA.ne', hn0.ne', hnm.ne'] <;> ring
      _ ≤ B := (div_le_iff₀ hdB).2 (by nlinarith only [hB])
  apply (le_div_iff₀ hn2).2
  calc
    3*n/(n+1)*n^2 =
        n^2 + n^2*(n-1)/(n+1) + n^3/(n+1) := by
          field_simp [hnp.ne'] <;> ring
    _ ≤ n^2+A+B := by linarith

/-- Actual finite arrays may supply the Cauchy hypotheses by exact
    cardinality and intensity-mass identities. -/
theorem stationary_p0_lower_of_finite_arrays
    {ι κ : Type*} (s : Finset ι) (t : Finset κ)
    (x : ι → ℝ) (y : κ → ℝ) (n : ℝ)
    (hn : 1 < n)
    (hs : (s.card : ℝ) = n^2-1)
    (ht : (t.card : ℝ) = (n^2-1)*n*(n-1))
    (hx : (∑ i ∈ s, x i) = n^2-n)
    (hy : (∑ i ∈ t, y i) = n^2*(n-1)) :
    3*n/(n+1) ≤
      (n^2+(∑ i ∈ s, x i^2)+(∑ i ∈ t, y i^2))/n^2 := by
  have hA := stationary_finite_square_mass s x
  have hB := stationary_finite_square_mass t y
  rw [hs, hx] at hA
  rw [ht, hy] at hB
  exact stationary_p0_lower_of_cauchy n _ _ hn hA hB

#print axioms max_radial_chart_margin
#print axioms max_radial_large_row_margin
#print axioms max_radial_all_cycle_margin
#print axioms max_radial_two_large_margin
#print axioms max_radial_large_cycle_center_margin
#print axioms stationary_finite_square_mass
#print axioms stationary_p0_lower_of_cauchy
#print axioms stationary_p0_lower_of_finite_arrays

end Bgs
