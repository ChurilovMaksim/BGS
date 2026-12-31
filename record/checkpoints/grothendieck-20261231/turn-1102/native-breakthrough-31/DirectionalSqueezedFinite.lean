import Lean

-- Only scaled rational exponents and linear no-wrap guards, not native frame/Egorov.
theorem hs_cubic_margin : 3*(561:Nat)<2000 := by decide
theorem narrow_growth_margin : (550:Nat)*101/100+5<600 := by decide
theorem tangent_grid_margin : (550:Nat)*101/100+5<400+230 := by decide
theorem curvature_margin : (550:Nat)*101/100+5<2*400 := by decide
theorem frame_H4_margin : 4*(230:Nat)<1000 ∧ 230<400 := by decide
theorem directional_subplanck_margin : (550:Nat)>500 ∧ 550*990>500*1000 := by decide
theorem no_wrap_linear_guard (a b : Int) (hypa : Int.natAbs a ≤ 1) (hypb : Int.natAbs b ≤ 6) (n : Int) (h : a-b=100*n) : n=0 := by omega

#print axioms hs_cubic_margin
#print axioms narrow_growth_margin
#print axioms tangent_grid_margin
#print axioms curvature_margin
#print axioms frame_H4_margin
#print axioms directional_subplanck_margin
#print axioms no_wrap_linear_guard
