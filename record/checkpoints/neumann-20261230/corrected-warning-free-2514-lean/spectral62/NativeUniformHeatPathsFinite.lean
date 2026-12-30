import Lean

/-! Finite grids, variance and certified integer margin kernels for a uniform
microscopic heat-path analogue. No Brownian process, concentration or true
native transport is formalized here. -/
namespace Bgs.NativeUniformHeatPaths

theorem dimension_tower_low (n : Int) (h : 41 ≤ n) : 0 < n ∧ 4 ≤ n := by omega

theorem clock_square_upper : (70:Nat)^2 < 3*41^2 := by decide

theorem drift_loss_grid : (10+6+3:Nat) < 20 := by decide

theorem drift_loss_level_one : (80+60+3:Nat) < 144 := by decide

theorem real_imag_budget (a b z : Int) (h₁ : 2*a≤z) (h₂ : 2*b≤z) :
    a+b≤z := by omega

theorem four_times_union_count (n : Int) (_hn : 0≤n) :
    4*(4*(n+1)+4*n) ≤ 32*(n+1) := by omega

theorem terminal_exp_margin_cleared : (200*100:Nat) > 40^2*4*3 := by decide

theorem increment_exp_margin_cleared (n : Int) (hn : 41 ≤ n) :
    9*200*100*n > 200^2*4*3 := by omega

theorem stronger_endpoint_margin_cleared :
    (200*3:Nat) = 5^2*4*3*2 := by decide

theorem stronger_increment_margin_cleared (n : Int) (hn : 41 ≤ n) :
    9*200*3*n > 20^2*4*3*2 := by omega

theorem select_four_mean :
    4673152693789712383157477273600285037566701 >
       4*1157132630735536199519235271186874236928000 := by decide

theorem select_four_path :
    3665646060220696046006366858647062549091053 >
       3*1157132630735536199519235271186874236928000 := by decide

theorem join_pair_coeff (m j : Int) : (m-j)+j=m := by omega

theorem grid_cardinality_cleared (n : Int) :
    n*(n*n)=n^3 := by grind

#print axioms dimension_tower_low
#print axioms clock_square_upper
#print axioms drift_loss_grid
#print axioms drift_loss_level_one
#print axioms real_imag_budget
#print axioms four_times_union_count
#print axioms terminal_exp_margin_cleared
#print axioms increment_exp_margin_cleared
#print axioms stronger_endpoint_margin_cleared
#print axioms stronger_increment_margin_cleared
#print axioms select_four_mean
#print axioms select_four_path
#print axioms join_pair_coeff
#print axioms grid_cardinality_cleared
end Bgs.NativeUniformHeatPaths
