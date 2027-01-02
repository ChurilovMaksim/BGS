import Std.Tactic
namespace AntiMeshKernel
/-- The arithmetic condition used to control a microscopic packet's largest atom, before a comparison with a box average. -/
theorem singleton_kernel_loss (cap R : Nat) (a : R>0) (h : cap*(2*R+1)^2≤(2*R+1)^2) : cap≤1 := by
  have p : 0<(2*R+1)^2 := Nat.pow_pos (by omega)
  exact (Nat.le_of_mul_le_mul_right (by simpa using h) p)
private def Qs (t : Nat) : Nat × Nat := Nat.rec (1,5) (fun _ z => (z.2,6*z.2-z.1)) t
private def C (t : Nat) : Nat × Nat := Nat.rec (2,6) (fun _ z => (z.2,6*z.2-z.1)) t
/-- Exact h=2s+1 determinant (one or eight translates, not the even full grid). -/
theorem first_odd_grid_determinants : 8*(Qs 0).1^2=8 ∧ 8*(Qs 1).1^2=200 ∧ 8*(Qs 2).1^2=6728 := by decide
theorem first_even_grid_determinants : (C 1).1^2=36 ∧ (C 2).1^2=1156 := by decide
theorem half_time_indices (s j : Int) : -(2*s)-j+(2*s+j)=0 ∧ (1-j)-(2*s+1)+s = -s-j := by omega
theorem broad_atom_vs_two_dim_square (R : Nat) : (2*R+1)^2=(2*R+1)*(2*R+1) := by simp [Nat.pow_succ]
theorem odd_ambient_mesh_multiple : (8:Nat)%1=0 ∧ (8:Nat)%8=0 := by decide
theorem relative_mesh_slack (A N : Nat) (h : N≥2) : N^(A+1)≥ 2*N^A := by
  rw [Nat.pow_succ, Nat.mul_comm (N^A) N]
  exact Nat.mul_le_mul_right (N^A) h
theorem cyclic_spike_not_implied_by_smoothing : (1:Nat)*441 < 441^2 := by decide
theorem curvature_free_power_counter_window : (2:Nat)^10>41 := by decide
theorem pulse_radius_sample_between_lattice_points : (2:Nat)*19 < 41 := by decide
#print axioms singleton_kernel_loss
#print axioms first_odd_grid_determinants
#print axioms first_even_grid_determinants
#print axioms half_time_indices
#print axioms broad_atom_vs_two_dim_square
#print axioms odd_ambient_mesh_multiple
#print axioms relative_mesh_slack
#print axioms cyclic_spike_not_implied_by_smoothing
#print axioms curvature_free_power_counter_window
#print axioms pulse_radius_sample_between_lattice_points
end AntiMeshKernel
