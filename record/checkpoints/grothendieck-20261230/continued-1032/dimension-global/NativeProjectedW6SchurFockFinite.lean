import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic

/-! Finite algebraic kernels for full projected W6 matched transfer and the
finite Schur reference; analytic and asymptotic arguments are not formalized. -/
namespace Bgs.ProjectedSchurFock
open scoped BigOperators

 theorem singleFactorTelescoping (x y : ℝ) : x*y-1 = (x-1)+x*(y-1) := by ring

/-- Single-hook rational numerator factorization. -/
theorem singleHookFactor (A C u v : ℝ) :
  (1-C*u)*(1+A*v)-(1-A*u)*(1+C*v) = (A-C)*(u+v) := by ring

/-- The nonzero opposite-radius residue never has a zero difference at distinct radii. -/
theorem oppositeRadii (A C : ℝ) (ha : 0 < A) (hc : 0 < C) (h : A < C) :
    0 < 1/A-1/C := by
  rw [show 1/A-1/C=(C-A)/(A*C) by field_simp]
  positivity

/-- Normalized diagonal block Cauchy inequality used for crossing-zero annihilation. -/
theorem finiteDiagonalCauchy {ι : Type*} (s : Finset ι) (v : ι → ℝ) :
    (∑ i ∈ s,v i)^2 ≤ (s.card:ℝ)*(∑ i ∈ s,(v i)^2) := by
  simpa using (Finset.sum_mul_sq_le_sq_mul_sq (R := ℝ) s (fun _ => 1) v)

/-- Every distinct collision-free allocation contributes the full multinomial factor. -/
theorem noCollisionFactor {ι : Type*} (s : Finset ι) (k : ι → ℕ)
    (hk : ∀ i ∈ s,k i ≤ 1) : ∏ i ∈ s, (k i).factorial = 1 := by
  apply Finset.prod_eq_one
  intro i hi
  have h := hk i hi
  interval_cases (k i) <;> simp

/-- Positive degree weights can be placed on either exponential tilt factor. -/
theorem normalizedProductBound (x y : ℝ) (_hx : 0 ≤ x) (_hy : 0 ≤ y) :
    (x+y)^2 ≤ 2*(x^2+y^2) := by nlinarith [sq_nonneg (x-y)]

/-- Scalar cancellation budget whenever the true positive moment is at most one. -/
theorem forcedNegativeMatched (T M : ℝ) (hT : T ≤ 1) (hM : 1 < M) : T-M < 0 := by linarith

/-- The logarithmic ratio forcing inequality for normalized signed remainder. -/
theorem relativeCancellation (T M : ℝ) (hT : 0 ≤ T) (hT' : T ≤ 1) (hM : 0 < M) :
    |1+(T-M)/M| ≤ 1/M := by
  have h : 1+(T-M)/M = T/M := by field_simp <;> ring
  rw [h, abs_of_nonneg (div_nonneg hT (le_of_lt hM))]
  exact div_le_div_of_nonneg_right hT' (le_of_lt hM)

/-- Collision-free diagonal tail bound at one leg index, elementary finite count. -/
theorem restrictedIndexCount {ι : Type*} [DecidableEq ι] (s t : Finset ι)
    (h : s⊆t) (l : ℕ) (hl : t.card≤l) : s.card≤l :=
  (Finset.card_le_card h).trans hl

end Bgs.ProjectedSchurFock

#print axioms Bgs.ProjectedSchurFock.singleFactorTelescoping
#print axioms Bgs.ProjectedSchurFock.singleHookFactor
#print axioms Bgs.ProjectedSchurFock.oppositeRadii
#print axioms Bgs.ProjectedSchurFock.finiteDiagonalCauchy
#print axioms Bgs.ProjectedSchurFock.noCollisionFactor
#print axioms Bgs.ProjectedSchurFock.normalizedProductBound
#print axioms Bgs.ProjectedSchurFock.forcedNegativeMatched
#print axioms Bgs.ProjectedSchurFock.relativeCancellation
#print axioms Bgs.ProjectedSchurFock.restrictedIndexCount
