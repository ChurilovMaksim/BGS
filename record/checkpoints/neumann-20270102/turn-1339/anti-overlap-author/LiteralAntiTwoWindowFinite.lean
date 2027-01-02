import Std
namespace LiteralAntiTwoWindow
open Lean.Grind
section Products
variable {R : Type} [Ring R]
/-- Exact closed seam at the first positive power, with the anti rather than periodic divisor. -/
theorem anti_mesh_square (a : R) : (a-1)*(a+1)=a*a-1 := by grind
theorem anti_mesh_four (a : R) :
 (a*a+1)*(a-1)*(a+1)=a*a*a*a-1 := by grind
theorem transport_power (a x y : R) (h:a*x=y*a): a*x*x=y*y*a := by
 calc _ = (y*a)*x := by rw [h]
      _ = y*(a*x) := by grind
      _ = y*(y*a) := by rw [h]
      _ = _ := by grind
/-- Removing the pinned scalar vanishes identically at a true bare scalar revival. -/
theorem subtract_scalar (s y : R) : (s-s)*y=0 := by grind
theorem centered_pair_linear (a b m n y : R) :
 ((a+b)-(m+n))*y=(a-m)*y+(b-n)*y := by grind
end Products
/-- Cube/quarter-time factor identities for the actual trace-six matrix in its integral quadratic algebra. -/
theorem odd_grid_recurrence5 (a : Int) (h:a^2=6*a-1) :
 a^3+1=5*a*(a+1) := by
 calc _ = a*(6*a-1)+1 := by rw [← h]; grind
      _ = 5*a*(a+1)+(a^2-6*a+1) := by grind
      _ = _ := by rw [h]; grind
theorem odd_grid_29 : (6:Nat)*5-1=29 := by decide
theorem genus_eight : (4:Int)*4-4*2=8 := by decide
theorem coarse_bin_alias (x y c d : Int) :
 (x*c+y*d)^2+(x*d-y*c)^2=(x^2+y^2)*(c^2+d^2) := by grind
theorem coarse_bin_cs (x y c d : Int) :
 (x*c+y*d)^2 ≤ (x^2+y^2)*(c^2+d^2) := by
 have h:=coarse_bin_alias x y c d
 have hp:0≤(x*d-y*c)^2:=by
  generalize x*d-y*c=z
  have hz:0≤z*z:=by
   by_cases h : 0≤z
   · exact Int.mul_nonneg h h
   · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  have he: z^2=z*z:=by grind
  omega
 omega
theorem orthogonal_residue_mass (x y : Int) :
 (x+y)^2=x^2+2*x*y+y^2 := by grind
theorem bounded_stationary_test (l y a b : Nat) (hl:l≤y) (hy:y≤a+b) : l≤a+b := by omega
theorem atomic_bracketing (x y d a b : Nat) (hx:x≤2*d) (hy:y≤2*d) (hab:a≤x) (hbb:b≤y) : a+b≤4*d := by omega
theorem heavy_singleton (s d : Nat) (h:d<s) : ¬ s≤d := by omega
theorem absolute_mass_twice (j p eps : Int) (hj : 0≤j) (hp:0≤p) (hj' : j≤eps) (hp':p≤eps) :
 -eps≤j-p ∧ j-p≤eps := by omega
#print axioms anti_mesh_four
#print axioms transport_power
#print axioms odd_grid_recurrence5
#print axioms coarse_bin_cs
#print axioms atomic_bracketing
end LiteralAntiTwoWindow
