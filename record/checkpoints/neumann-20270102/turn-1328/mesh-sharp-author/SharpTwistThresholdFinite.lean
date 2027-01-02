import Std
/-! Exact finite arithmetic kernels only. No formalization of analytic semiclassics,
field norms, torus boundary counting, or the real-space volume principle. -/
namespace Bgs.SharpTwistThreshold

theorem primitive_surjection (q s a b t : Int) (h : q*a+s*b=1) :
    ∃ x y : Int, q*x+s*y=t := by
  exact ⟨a*t,b*t,by calc
      q*(a*t)+s*(b*t)=(q*a+s*b)*t := by grind
      _=t := by simp [h]⟩

theorem source_target_dot (a b c d q s x y : Int) :
  q*(a*x+b*y)+s*(c*x+d*y)=(a*q+c*s)*x+(b*q+d*s)*y := by grind

theorem lifted_phase_difference (q s a b u v N j k : Int)
    (h : a=u+N*j) (g : b=v+N*k) :
    q*a+s*b-(q*u+s*v)=N*(q*j+s*k) := by rw [h,g]; grind

theorem strongly_missing_grid (N seen missing : Nat) (h : seen+missing=N)
    (l : 8*seen ≤ N+8) : 7*N≤8*missing+8 := by omega

theorem shortest_forces_primitive (a b n : Nat)
    (hb : 0<b) (hn : 2≤n) (h : a=n*b) : b<a := by
  have t := Nat.mul_le_mul_right b hn
  omega

theorem pell_commuting_block (a b : Int) (norm : a*a - 2*b*b=1) :
    a*a+2*b*b-1=4*b*b := by grind

theorem pell_cubic_slow_fast (a b : Int) :
    (a*a+2*b*b)*b + 2*a*b*a = 3*a*a*b+2*b*b*b := by grind

theorem fast_already_larger (b : Nat) (h : 0<b) : 2*b<2*(3*b+8*b*b*b) := by omega

theorem rectangle_cov_product (a b : Int) :
    (2*a)*(4*a)*(2*b)*(4*b)=64*a*a*b*b := by grind

theorem primitive_not_coordinatewise_unit : (2:Int)*(-1)+3*1=1 := by decide

theorem difference_of_overlap_vectors (a b : Int) (h : a≠b) : a-b≠0 := by omega

theorem determinant_cut_lower (N b : Nat) (h : N=2*b+1) : 2*b<N ∧ N≤2*b+1 := by omega

#print axioms primitive_surjection
#print axioms source_target_dot
#print axioms lifted_phase_difference
#print axioms strongly_missing_grid
#print axioms shortest_forces_primitive
#print axioms pell_commuting_block
#print axioms pell_cubic_slow_fast
#print axioms fast_already_larger
#print axioms rectangle_cov_product
#print axioms primitive_not_coordinatewise_unit
#print axioms difference_of_overlap_vectors
#print axioms determinant_cut_lower
end Bgs.SharpTwistThreshold
