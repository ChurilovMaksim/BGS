import Mathlib.Tactic

/-! Exact arithmetic for corrected historical rare-clock statements.
    These theorems are not formalizations of the underlying operator
    expansion, phase decomposition, or canonical form-factor proof. -/
namespace Bgs.LegacyAuditRareClockArithmetic

/-- A common negative prefactor reverses the numerator signs. -/
theorem negative_prefactor {p a b : ℤ} (hp : p < 0) (ha : a < 0) (hb : 0 < b) :
    0 < p*a ∧ p*b < 0 :=
  ⟨mul_pos_of_neg_of_neg hp ha, mul_neg_of_neg_of_pos hp hb⟩

/-- TRACE822: the changing numerator is negative, the preserving
    numerator positive. This certifies orientation only. -/
theorem dark_boundary_labels :
    0 < (-1 : ℤ) * (-7925304600) ∧ (-1 : ℤ) * 108944361120 < 0 := by
  norm_num

/-- TRACE672: comparing the positive square-root denominator to 300
    uses 100000, not 1000. -/
theorem denominator_square_margin : (300 : ℕ)^2 < 100000 := by norm_num

/-- TRACE806: crossing the positive denominators in
    N²s³/(1-s) < (845/10^6)², s=N/10^80. -/
def oneAbelGuard (N : ℕ) : Prop :=
  N < 10^80 ∧ N^5 * 10^12 < 845^2 * (10^80)^2 * (10^80-N)

theorem oneAbel26 : oneAbelGuard (41^26) := by norm_num [oneAbelGuard]
theorem oneAbel27 : oneAbelGuard (41^27) := by norm_num [oneAbelGuard]
theorem oneAbel28 : oneAbelGuard (41^28) := by norm_num [oneAbelGuard]
theorem oneAbel29 : oneAbelGuard (41^29) := by norm_num [oneAbelGuard]

/-- The four canonical clock weights with the strict .003 chord bound. -/
theorem four_clock_floor :
    ((1 : ℚ)-(3/1000)^2) * (16*2228/1681) > 212/10 := by norm_num

end Bgs.LegacyAuditRareClockArithmetic

#print axioms Bgs.LegacyAuditRareClockArithmetic.negative_prefactor
#print axioms Bgs.LegacyAuditRareClockArithmetic.dark_boundary_labels
#print axioms Bgs.LegacyAuditRareClockArithmetic.denominator_square_margin
#print axioms Bgs.LegacyAuditRareClockArithmetic.oneAbel26
#print axioms Bgs.LegacyAuditRareClockArithmetic.oneAbel27
#print axioms Bgs.LegacyAuditRareClockArithmetic.oneAbel28
#print axioms Bgs.LegacyAuditRareClockArithmetic.oneAbel29
#print axioms Bgs.LegacyAuditRareClockArithmetic.four_clock_floor
