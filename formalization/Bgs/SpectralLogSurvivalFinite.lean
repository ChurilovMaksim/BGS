import Lean

-- Only scaled-integer arithmetic guards used by the analytical spectral/log arguments.
-- No matrix spectral calculus, convergence, or native dynamical theorem formalized.

theorem tiny_spectral_support : (1 : Nat) < 2 := by decide

theorem tiny_separation_exact (eps : Int) (h : eps ≤ 1) :
    2 ≤ 5 - 2 - eps := by omega

theorem log_no_wrap : (7 : Nat) < 8 := by decide

theorem cat_inverse_columns :
    (3 : Int)*3+2*(-4)=1 ∧ 3*(-2)+2*3=0 ∧
    4*3+3*(-4)=0 ∧ 4*(-2)+3*3=1 := by decide

theorem inverse_column_guard : Int.natAbs (3 : Int)+Int.natAbs (-4 : Int) = 7 ∧
    Int.natAbs (-2 : Int)+Int.natAbs (3 : Int) = 5 := by decide

theorem two_sided_no_wrap : (8 : Nat) < 20 := by decide

#print axioms tiny_spectral_support
#print axioms tiny_separation_exact
#print axioms log_no_wrap
#print axioms cat_inverse_columns
#print axioms inverse_column_guard
#print axioms two_sided_no_wrap
