import Std
/-! Exact lattice kernels used by the growing-slope and spatial-mark argument.
No asymptotic or analytic Poisson theorem is claimed as kernel formalized. -/
namespace BGS.PolynomialSlopePoissonFinite
/-- The characters e(x) and e(x+y) fix only a trivial torus displacement.
This is the integral-lift calculation at an arbitrary modulus. -/
theorem axes_pair_x_diag (n x y i j : Int)
    (hx : x = n*i) (hxy : x+y = n*j) : y = n*(j-i) := by
  rw [Int.mul_sub]
  omega
theorem axes_pair_y_diag (n x y i j : Int)
    (hy : y = n*i) (hxy : x+y = n*j) : x = n*(j-i) := by
  rw [Int.mul_sub]
  omega
/-- If the finite common period is at most the product, some coordinate
period has square at least that common period; no invertible coordinate
over a composite residue ring is assumed. -/
theorem coordinate_period (n a b : Nat) (h : n ≤ a*b) :
    n ≤ (max a b)*(max a b) := by
  exact Nat.le_trans h (Nat.mul_le_mul (Nat.le_max_left a b) (Nat.le_max_right a b))
/-- An absolutely submodular determinant congruent to zero is genuinely zero. -/
theorem no_short_alias (d n : Nat) (h : d<n) (ha : d%n=0) : d=0 := by
  rwa [Nat.mod_eq_of_lt h] at ha
/-- Covering the sparse test by b full lines is a joint-event estimate;
the normalization of an individual tiny thinning never enters. -/
theorem pairCover (hits a b g : Nat) (h : hits ≤ a*b) (ha : a ≤ g) (hb : b ≤ g) :
    hits ≤ g*g := Nat.le_trans h (Nat.mul_le_mul ha hb)
end BGS.PolynomialSlopePoissonFinite
#print axioms BGS.PolynomialSlopePoissonFinite.axes_pair_x_diag
#print axioms BGS.PolynomialSlopePoissonFinite.axes_pair_y_diag
#print axioms BGS.PolynomialSlopePoissonFinite.coordinate_period
#print axioms BGS.PolynomialSlopePoissonFinite.no_short_alias
#print axioms BGS.PolynomialSlopePoissonFinite.pairCover
