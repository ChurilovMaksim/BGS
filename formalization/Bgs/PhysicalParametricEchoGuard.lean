import Mathlib.Analysis.Complex.Basic
import Mathlib.Data.Finset.Basic
import Mathlib.Tactic.Group
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Bgs.PhysicalParametricEcho

/-- All-start relative increments are exactly conjugate; no effective long-time
classical approximation is used. -/
theorem stationary_echo {G : Type*} [Group G] (u v : G) (m r : ℕ) :
    (v^m * (u^m)⁻¹)⁻¹ * (v^(m+r) * (u^(m+r))⁻¹)
     = u^m * (v^r * (u^r)⁻¹) * (u^m)⁻¹ := by
  simp [pow_add, mul_assoc]

/-- Min covariance is exactly the number of common clock ticks. -/
theorem partial_clock_overlap (a b : ℕ) :
    ((Finset.range a) ∩ (Finset.range b)).card = min a b := by
  simp [Finset.range_inter_range]

/-- Brownian covariance and the cubic polynomial for two signed endpoints. -/
theorem two_signed_levels (a b x y : ℝ) (h : a ≤ b) :
    a*(x+y)^2+(b-a)*y^2=x^2*a+2*x*y*min a b+y^2*b ∧
    a*(x+y)^3+(b-a)*y^3=x^3*a+3*x^2*y*min a b+3*x*y^2*min a b+y^3*b := by
  rw [min_eq_left h]
  constructor <;> ring

/-- Exact native signed constants after Fourier enumeration. -/
theorem native_constants :
    (66033/160000:ℚ)+2*(-7/2000000)=1650797/4000000 ∧
    (-908755200:ℚ)/4000^3=-141993/10000000 := by norm_num

/-- Explicit outward Cauchy margins for the tiny but genuinely nonzero pin. -/
theorem literal_hessian_skew_margins :
    (12/100:ℚ)*10^22/(10^61-1) < 13/10^41 ∧
    (36/100:ℚ)*10^33/(10^61-1) < 4/10^29 := by norm_num

#print axioms stationary_echo
#print axioms partial_clock_overlap
#print axioms two_signed_levels
#print axioms native_constants
#print axioms literal_hessian_skew_margins
end Bgs.PhysicalParametricEcho
