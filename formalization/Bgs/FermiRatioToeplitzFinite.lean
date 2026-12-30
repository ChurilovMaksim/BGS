import Mathlib
namespace Bgs.FermiRatioToeplitzFinite

theorem boundaryMinor (a n t u v : ℝ) :
    t^2*(a-n*u)*(a-n*v) - (a-n*u*t^2)*(a-n*v*t^2) =
      (t^2-1)*(a^2-n^2*u*v*t^2) := by ring

theorem endDeterminant (A C z : ℝ) :
    (1-A*C)^2-(A-C)^2*z =
      (1-A^2)*(1-C^2)+(A-C)^2*(1-z) := by ring

theorem leadingMinorRecurrence (a n C q : ℝ) :
    (1+C^2)*(a-n*C^2*q)-C^2*(a-n*q) =
      a-n*C^4*q := by ring

theorem scalarNormalization (A C : ℝ)
    (hA : A ≠ 0) (hC : C ≠ 0) :
    A/C*((A-C)*(1-A*C)/A)^2 =
       (A-C)^2*(1-A*C)^2/(A*C) := by
  field_simp
  <;> ring

theorem wedgeScalar (a c b : ℝ) (ha : a ≠ 0) (hc : c ≠ 0)
    (hz : a-a⁻¹ ≠ 0) :
    b*a*(c-c⁻¹) = b*(a^2-1)*(c-c⁻¹)/(a-a⁻¹) := by
  have heq : a*(a-a⁻¹)=a^2-1 := by field_simp <;> ring
  apply (eq_div_iff hz).2
  rw [← heq]
  ring

theorem balancedCrossCharges (N a b f g : ℤ)
    (h : a+f=b+g) : N+a-g=N+b-f := by omega

theorem reflectionExchange (N m r s : ℤ) :
    N+(m+N-r-s)-((N-s)+(N-r)) = m := by ring

#print axioms boundaryMinor
#print axioms endDeterminant
#print axioms leadingMinorRecurrence
#print axioms scalarNormalization
#print axioms wedgeScalar
#print axioms balancedCrossCharges
#print axioms reflectionExchange
end Bgs.FermiRatioToeplitzFinite
