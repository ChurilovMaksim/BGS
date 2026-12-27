import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.NormNum

/-! Exact rational constants only; the true clean Weyl operator estimate uses the analytic proof. -/
namespace NativeCleanHighPowerFinite

def near (p : ℕ) : ℚ := (1/2^(2*p)) + (1/2^(3*p)) + (1/2^(4*p)) + (1/2^(2*p))/(1-1/2^p)
def cap20 : ℚ := (66*(15*20/152 : ℚ))^20 + (14*(15*20/76 : ℚ)^2)^20 + 1
def bc20 : ℚ := 24*(2*10^18)*38*cap20/10^80
def br20 : ℚ := 4*(2*10^18)*228*cap20/10^80

theorem relative_generator_cap : 176*(11/4 : ℚ)^36 < 2*10^18 := by norm_num

theorem column_residual : (24*(2*10^18)/10^80 : ℚ) < 1/100-1/101 := by norm_num

theorem row_residual : (4*(2*10^18)/10^80 : ℚ) < 1/605-1/606 := by norm_num

theorem equal_schur_caps : bc20 = br20 := by norm_num [bc20, br20, cap20]

theorem exact_far_margin : bc20 < (11/10^13 : ℚ) := by norm_num [bc20, cap20]

theorem exact_near_margin : near 20 < (182/10^14 : ℚ) := by norm_num [near]

theorem exact_contraction_margin : (101/100 : ℚ)*near 20+bc20 < 1/(3*10^11) := by norm_num [near, bc20, cap20]

#print axioms relative_generator_cap
#print axioms column_residual
#print axioms row_residual
#print axioms equal_schur_caps
#print axioms exact_far_margin
#print axioms exact_near_margin
#print axioms exact_contraction_margin
end NativeCleanHighPowerFinite
