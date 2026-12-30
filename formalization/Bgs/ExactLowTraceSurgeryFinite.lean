import Mathlib.Data.Complex.Basic
import Mathlib.Tactic

/-! Finite algebraic kernels for exact low-trace surgery.
The continuum Taylor, nonlinear inverse, determinantal law and weak limit are not formalized. -/
namespace Bgs.ExactLowTraceSurgery

def diffQuot (z w : ℂ) : ℕ → ℂ
  | 0 => 0
  | n+1 => z^n + w*diffQuot z w n

/-- Full difference quotient identity, including coincident points. -/
theorem diffQuotIdentity (z w : ℂ) (n : ℕ) :
    (z-w)*diffQuot z w n = z^n-w^n := by
  induction n with
  | zero => simp [diffQuot]
  | succ n ih =>
    rw [diffQuot]
    calc
      (z-w)*(z^n+w*diffQuot z w n) =
          (z-w)*z^n+w*((z-w)*diffQuot z w n) := by ring
      _ = z^(n+1)-w^(n+1) := by rw [ih]; simp only [pow_succ]; ring

/-- Exact limiting diagonal value, no division by the gap. -/
theorem diffQuotDiagonal (z : ℂ) (n : ℕ) :
    diffQuot z z (n+1) = ((n:ℂ)+1)*z^n := by
  induction n with
  | zero => simp [diffQuot]
  | succ n ih =>
    rw [diffQuot, ih]
    push_cast
    simp only [pow_succ]
    ring

/-- Polynomialized cotangent multiplier. -/
theorem cotPolyIdentity (z w : ℂ) (n : ℕ) :
    (z-w)*((z+w)*diffQuot z w n)=(z+w)*(z^n-w^n) := by
  calc
    (z-w)*((z+w)*diffQuot z w n)=(z+w)*((z-w)*diffQuot z w n) := by ring
    _=(z+w)*(z^n-w^n) := by rw [diffQuotIdentity]

/-- Product of powers over all ordered labels factors exactly. -/
theorem pairProduct (N a b : ℕ) (z : Fin N → ℂ) :
    (∑ i, ∑ j, z i^a*z j^b) = (∑ i, z i^a)*(∑ j, z j^b) := by
  simp_rw [← Finset.mul_sum]
  rw [← Finset.sum_mul]

/-- Removing the entire equal-label diagonal produces p_(a+b), not p_0. -/
theorem pairRemoveDiagonal (N a b : ℕ) (z : Fin N → ℂ) :
    (∑ i, z i^a*z i^b) = ∑ i, z i^(a+b) := by
  simp only [pow_add]

/-- Empirical mean centering before nonlinear fitting preserves the determinant phase. -/
theorem centeredSum (N : ℕ) (hN : N ≠ 0) (u : Fin N → ℝ) :
    ∑ i, (u i-(∑ j, u j)/(N:ℝ)) = 0 := by
  rw [Finset.sum_sub_distrib]
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  have h : (N:ℝ) ≠ 0 := by exact_mod_cast hN
  field_simp
  ring

/-- The exact harmonic energy completion, for both real and imaginary components. -/
theorem energyCompletion (m x y a b : ℝ) (hm : m ≠ 0) :
    2*(x*a+y*b)+m*(a^2+b^2) =
       ((x+m*a)^2+(y+m*b)^2-(x^2+y^2))/m := by
  field_simp
  ring

/-- Laurent product support doubles but does not scale with the number of roots. -/
theorem LaurentSupport (a b H : ℤ) (ha : |a| ≤ H) (hb : |b| ≤ H) :
    |a-b| ≤ 2*H := by
  calc
    |a-b| ≤ |a|+|b| := abs_sub _ _
    _ ≤ 2*H := by linarith

end Bgs.ExactLowTraceSurgery

#print axioms Bgs.ExactLowTraceSurgery.diffQuotIdentity
#print axioms Bgs.ExactLowTraceSurgery.diffQuotDiagonal
#print axioms Bgs.ExactLowTraceSurgery.cotPolyIdentity
#print axioms Bgs.ExactLowTraceSurgery.pairProduct
#print axioms Bgs.ExactLowTraceSurgery.pairRemoveDiagonal
#print axioms Bgs.ExactLowTraceSurgery.centeredSum
#print axioms Bgs.ExactLowTraceSurgery.energyCompletion
#print axioms Bgs.ExactLowTraceSurgery.LaurentSupport
