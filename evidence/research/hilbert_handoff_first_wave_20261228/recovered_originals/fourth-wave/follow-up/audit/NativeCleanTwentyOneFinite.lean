import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.NormNum

/-! Exact rational kernel guards. The actual Weyl/Dyson, Schur and phase theorem is analytic. -/
namespace NativeCleanTwentyOneFinite

def D : ℚ := 12*10^17
def tau : ℚ := 1/10^80
def a : ℚ := 399/100
def near (p : ℕ) : ℚ := (1/2^(2*p))+(1/2^(3*p))+(1/2^(4*p))+(1/2^(2*p))/(1-1/2^p)
def farOne (p : ℕ) : ℚ := 500*D*tau*36^p*(11/4)^4*(3*((p+1 : ℕ) : ℚ)/(8*a))^(p+1)
def farReverse (p : ℕ) : ℚ := 5*D*tau*12^p*(3*((2*p+1 : ℕ) : ℚ)/(8*a))^(2*p+1)

theorem relative_generator_cap : 176*(11/4 : ℚ)^36 < D := by norm_num [D]
theorem relative_binomial_valid : 9*D*tau < 1/2 := by norm_num [D,tau]
theorem nonreverse_charge_column : 24*20 ≤ (500:ℚ) := by norm_num
theorem nonreverse_charge_row : 4*121 ≤ (500:ℚ) := by norm_num
theorem reverse_charge_column : 24/(56/10:ℚ) < 5 := by norm_num
theorem reverse_charge_row : 4*(1032/1000:ℚ) < 5 := by norm_num
theorem reverse_cross_dyadic_ratio : 64*(1032/1000:ℚ)/(56/10) < 12 := by norm_num
theorem exponent_drift : 500*D*tau < 4-a := by norm_num [D,tau,a]
theorem far_one_cap : farOne 21 < (145/10^20:ℚ) := by norm_num [farOne,D,tau,a]
theorem far_reverse_cap : farReverse 21 < (3324/10^16:ℚ) := by norm_num [farReverse,D,tau,a]
theorem near_cap : near 21 < (4548/10^16:ℚ) := by norm_num [near]
theorem contraction_cap : (101/100:ℚ)*near 21 + farOne 21 + farReverse 21 < 1/10^12 := by
  norm_num [near,farOne,farReverse,D,tau,a]

#print axioms relative_generator_cap
#print axioms relative_binomial_valid
#print axioms nonreverse_charge_column
#print axioms nonreverse_charge_row
#print axioms reverse_charge_column
#print axioms reverse_charge_row
#print axioms reverse_cross_dyadic_ratio
#print axioms exponent_drift
#print axioms far_one_cap
#print axioms far_reverse_cap
#print axioms near_cap
#print axioms contraction_cap
end NativeCleanTwentyOneFinite
