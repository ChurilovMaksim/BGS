import Std
-- Centered angular second differential after periodic integration:
-- algebraic coefficients of the mixed derivative and its integration-by-parts term.
theorem centeredMixedCancellation (x : Int) :
    -(2*x) + x = -x := by omega
-- Exact rank-one full Haar form-factor coefficient cancellation.
theorem traceWardCoeff (m n : Int) :
    2*m*m - 2*m*(m-1) - 2*m*(n+1) = -(2*m*n) := by
    simp only [Int.mul_sub, Int.mul_add]
    omega
-- Covariance expansion, seen in a commuting scalar algebra.
theorem covarianceExpansion (a e f u v : Int) :
    (a+e)*u*(a+f)*v = a*u*a*v+a*u*f*v+e*u*a*v+e*u*f*v := by
    simp only [Int.add_mul, Int.mul_add]
    omega
#print axioms centeredMixedCancellation
#print axioms traceWardCoeff
#print axioms covarianceExpansion
