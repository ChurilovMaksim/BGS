import Lean

/-! Exact finite combinatorial/algebraic kernels only. The physical L12 input,
trigonometric bounds, limiting pin integrals and asymptotic statements are not axioms. -/
namespace Bgs.PhysicalPostPressureGroundStateFinite

theorem full_edge_index (k j : Nat) (hj : j ≤ k) : k - (k-j)=j := by omega

theorem triangular_edge (k j : Rat) : k-(k-j)=j := by grind

theorem endpoint_linear_sum (j : Int) :
  (j+1)*(j+2)*3+j*(j+1)*(j+2)=(j+1)*(j+2)*(j+3) := by grind

theorem cubic_endpoint_increment (j : Int) :
  (j+1)*(j+2)*(j+3)-j*(j+1)*(j+2)=3*(j+1)*(j+2) := by grind

theorem recurrence_internal (l r h a : Rat) (hh : l+r=2*h*a) :
  (l+r)/2-h*a=0 := by grind

theorem shifted_rayleigh (A B h t : Rat) :
  (A-h*B)+(h-t)*B=A-t*B := by grind

theorem mass_from_rayleigh (m b r : Rat) (h : r ≤ b*m) (hb : 0 < b) :
  r/b ≤ m := by
  apply Classical.byContradiction
  intro hn
  have hh : m < r/b := by grind
  have hk : b*m < r := (Rat.lt_div_iff' hb).1 hh
  grind

theorem signed_positivepart_test (a b : Rat) (h : a ≤ b) (hb : 0 ≤ b) :
  max a 0 ≤ b := by grind

theorem two_grid_total (G s t : Nat) : (s+t)*G+t=s*G+t*(G+1) := by grind

theorem two_grid_bulk (G s t : Nat) (ht : t ≤ s) :
 (s-t)*G+t*(G+1)=s*G+t := by
  obtain ⟨u,hu⟩:=Nat.le.dest ht
  subst s
  simp [Nat.add_mul, Nat.mul_add, Nat.add_comm, Nat.add_assoc]

theorem closed_arc_endpoint_zero (c b : Rat) : (c-c)*b=0 := by grind

theorem sine_row_linear_error (b d e : Rat) :
  b*(d+e)-b*d=b*e := by grind

theorem all_edge_tower_calendar (n : Nat) : 41^(n+1)=41*41^n := by
  rw [Nat.pow_succ, Nat.mul_comm]

end Bgs.PhysicalPostPressureGroundStateFinite
