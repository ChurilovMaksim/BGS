import Mathlib
open scoped BigOperators

/-!
Scalar algebra of the unitary nonbacktracking coefficient law only.
No matrix determinant, analytic logarithm, operator norm estimate, or
asymptotic trace theorem is formalized here. Compilation pending.
-/
namespace Bgs.NonbacktrackingScalarGuard

theorem cyclotomic_product {R : Type*} [CommRing R] (x : R) :
    (1 - x) * (1 + x + x^2) = 1 - x^3 := by ring

/-- Stable reduced vertex coefficient; the edge factor contributes the
separate first-order correction. -/
def reducedCoeff (n : ℕ) : ℤ :=
  if n % 3 = 0 then 2 else -1

def fullCoeff (n : ℕ) : ℤ :=
  reducedCoeff n + if n = 1 then 1 else 0

theorem reducedCoeff_periodic (n : ℕ) :
    reducedCoeff (n + 3) = reducedCoeff n := by
  unfold reducedCoeff
  have h : (n + 3) % 3 = n % 3 := by omega
  rw [h]

theorem reducedCoeff_three_sum (n : ℕ) :
    reducedCoeff n + reducedCoeff (n+1) + reducedCoeff (n+2) = 0 := by
  unfold reducedCoeff
  by_cases h0 : n % 3 = 0
  · have h1 : (n+1) % 3 ≠ 0 := by omega
    have h2 : (n+2) % 3 ≠ 0 := by omega
    norm_num [h0, h1, h2]
  · by_cases h1 : n % 3 = 1
    · have h2 : (n+1) % 3 ≠ 0 := by omega
      have h3 : (n+2) % 3 = 0 := by omega
      norm_num [h0, h2, h3]
    · have h2 : (n+1) % 3 = 0 := by omega
      have h3 : (n+2) % 3 ≠ 0 := by omega
      norm_num [h0, h2, h3]

theorem fullCoeff_one : fullCoeff 1 = 0 := by norm_num [fullCoeff, reducedCoeff]

theorem fullCoeff_ge_two (n : ℕ) (hn : 2 ≤ n) :
    fullCoeff n = reducedCoeff n := by
  simp [fullCoeff, show n ≠ 1 by omega]

/-- At the flat finite block the edge-factor linear term cancels the
vertex-factor linear term exactly, before taking any limit. -/
theorem flat_first_coeff (D : ℚ) (hD : D ≠ 0) :
    (D^2 - 2*D)/D - D*(1-2/D) = 0 := by
  field_simp [hD] <;> ring

/-- Rational quadratic factor after multiplying the two opposite vertex
eigenvalue factors of the finite flat model. -/
theorem flat_opposite_factors (x q : ℚ) :
    (1-x+(1-q)*x^2)*(1+x+(1-q)*x^2) =
      1+(1-2*q)*x^2+(1-q)^2*x^4 := by ring

end Bgs.NonbacktrackingScalarGuard

#print axioms Bgs.NonbacktrackingScalarGuard.cyclotomic_product
#print axioms Bgs.NonbacktrackingScalarGuard.reducedCoeff_periodic
#print axioms Bgs.NonbacktrackingScalarGuard.reducedCoeff_three_sum
#print axioms Bgs.NonbacktrackingScalarGuard.fullCoeff_one
#print axioms Bgs.NonbacktrackingScalarGuard.fullCoeff_ge_two
#print axioms Bgs.NonbacktrackingScalarGuard.flat_first_coeff
#print axioms Bgs.NonbacktrackingScalarGuard.flat_opposite_factors
