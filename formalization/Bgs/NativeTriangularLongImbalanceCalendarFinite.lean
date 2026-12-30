import Mathlib.Tactic

/-! Finite algebraic kernels for the complete signed long-calendar theorem.
No dynamical, Cauchy, spectral or finite-dimensional BGS result is formalized. -/
namespace Bgs.NativeTriangularLongImbalanceCalendarFinite

/-- The order-two logarithmic coefficients of a local signed-charge factor. -/
theorem quadratic_log (u v a b zp zm z2p z2m : ℚ) :
  u*v+z2p*a+z2m*b-(zp*u+zm*v)^2/2 =
  (1-zp*zm)*u*v+z2p*a-zp^2*u^2/2+z2m*b-zm^2*v^2/2 := by ring

/-- Local unmarked and matched reference exponents differ by the exact mixed term. -/
theorem matched_bridge (u v a b : ℚ) :
  u*v+a+b-(u+v)^2/2 - (u*v) = a-u^2/2+b-v^2/2-u*v := by ring

/-- Multiplication keeps the lower degree cost per marker. -/
theorem degree_support_mul (D p q r s : ℕ) (h : D*r ≤ p) (h' : D*s ≤ q) :
    D*(r+s) ≤ p+q := by
  rw [Nat.mul_add]
  omega

/-- A nonzero charge requires at least one local occupation. -/
theorem charged_degree_floor (d k l : ℕ) (h : k ≠ l) : d ≤ d*(k+l) := by
  have hkl : 1 ≤ k+l := by omega
  calc
    d = d*1 := by simp
    _ ≤ d*(k+l) := Nat.mul_le_mul_left _ hkl

/-- A large charge fails the balanced degree cap. -/
theorem nonunit_above_degree (d k l cap : ℕ)
    (h : cap < d*((k-l)+(l-k))) : d*k > cap ∨ d*l > cap := by
  by_cases hf : k ≤ l
  · have hh : (k-l)+(l-k) ≤ l := by omega
    right
    exact lt_of_lt_of_le h (Nat.mul_le_mul_left _ hh)
  · have hh : (k-l)+(l-k) ≤ k := by omega
    left
    exact lt_of_lt_of_le h (Nat.mul_le_mul_left _ hh)

/-- Reflection strictly raises the total input clock under its strict seam condition. -/
theorem reflected_clock (N p r s : ℕ) (h : r+s<N) :
    p < p+(N-r-s) := by omega

/-- Both source derivative multipliers are bounded by N². -/
theorem derivative_bounds (N r s : ℕ) (h : r+s≤N) :
    r*s≤N*N ∧ (N-s)*(N-r)≤N*N := by
  constructor
  · exact Nat.mul_le_mul (by omega) (by omega)
  · exact Nat.mul_le_mul (by omega) (by omega)

#print axioms quadratic_log
#print axioms matched_bridge
#print axioms degree_support_mul
#print axioms charged_degree_floor
#print axioms nonunit_above_degree
#print axioms reflected_clock
#print axioms derivative_bounds
end Bgs.NativeTriangularLongImbalanceCalendarFinite
