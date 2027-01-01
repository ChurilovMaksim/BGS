import Std

/-! Scoped finite multiplicity identities and finite survival algebra only.
The matrix Poisson and limiting measure theorem is in the analytic source. -/

theorem truncated_multiplicity_increment (m r : Nat) :
    min m (r+1) = min m r + (if r<m then 1 else 0) := by
  split <;> omega

theorem two_rank_truncation (m : Nat) :
    min m 2 = (if 0<m then 1 else 0) + (if 1<m then 1 else 0) := by
  split <;> split <;> omega

theorem two_clock_survival (a b : Rat) (h : a+b=1) :
    2*a + 3*b = (1-a*0) + (a+b) + b := by grind

theorem real_phase_difference (x y : Rat) :
    (x+y)^2 - (x-y)^2 = 4*x*y := by grind

#print axioms truncated_multiplicity_increment
#print axioms two_rank_truncation
#print axioms two_clock_survival
#print axioms real_phase_difference
