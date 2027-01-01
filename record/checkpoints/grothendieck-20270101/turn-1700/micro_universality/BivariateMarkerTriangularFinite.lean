import Std
/-! Exact signed triangular two-marker reindexing only. -/
theorem individual_reflected_degree_left (N A B g n nd a b : Int)
    (hg : g=N-A-B) (hn : nd=g-n-a-b) :
    N-B-n-b=A+nd+a := by omega

theorem individual_reflected_degree_right (N A B g n nd a b : Int)
    (hg : g=N-A-B) (hn : nd=g-n-a-b) :
    N-A-n-a=B+nd+b := by omega

theorem reflected_constant_two_degrees (N A B g : Int) (hg : g=N-A-B) :
    N-B=A+g ∧ N-A=B+g := by omega

theorem bivariate_full_row (P T S : Rat) :
    P-P*T-P*S+P*T*S=P*(1-T)*(1-S) := by grind

theorem terminal_partial_row (P T S : Rat) :
    P-P*T-P*S=P*(1-T)*(1-S)-P*T*S := by grind

#print axioms individual_reflected_degree_left
#print axioms individual_reflected_degree_right
#print axioms reflected_constant_two_degrees
#print axioms bivariate_full_row
#print axioms terminal_partial_row
