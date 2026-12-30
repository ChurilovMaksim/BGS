import Lean

/-! Finite algebraic kernels. Not a formalization of group heat, determinant
integration, moment determinacy, or Cauchy inversion. -/
namespace Bgs.ReciprocalOffshell

def Edge (N n m : Int) : Prop :=
  ∃ i j : Int, 0 ≤ i ∧ i < j ∧ j < N ∧ i - n < 0 ∧ N ≤ j+n ∧ m=n+j-i

theorem edge_exact (N n m : Int) (hn : 1 ≤ n) :
    Edge N n m ↔ 1 ≤ m-n ∧ m-n < N ∧ N+1 ≤ m+n := by
  constructor
  · rintro ⟨i,j,h⟩
    omega
  · intro h
    by_cases h0 : N ≤ m
    · refine ⟨0,m-n,?_⟩
      omega
    · refine ⟨N-m,N-n,?_⟩
      omega

theorem swap_antisymmetry (x y u v : Int) :
    (x*v-u*y)+(y*u-v*x)=0 := by grind

theorem heat_scalars_cleared (a b L x y : Int) :
    a*(L-y)+b*(1-L) + b*(L-x)+a*(1-L) = a*(1-y)+b*(1-x) := by grind

theorem affine_detector_cleared (a b L y : Int) :
    a*(L-y)+b*(1-L)=(a-b)*L+b-a*y := by grind

theorem diagonal_blind (a L y : Int) :
    a*(L-y)+a*(1-L)=a*(1-y) := by grind

theorem replica_radius_cleared (N K A : Int) :
    K*A*N=A*(K*N) := by grind

theorem odd_removed_factor (m j : Nat) :
    2*m+1+2*j=2*(m+j)+1 := by omega

def forwardDiffSum (h : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => forwardDiffSum h n + (h (n+1)-h n)

theorem cauchy_step_telescope (h : Nat → Int) (n : Nat) :
    forwardDiffSum h n = h n - h 0 := by
  induction n with
  | zero => simp [forwardDiffSum]
  | succ n ih => simp only [forwardDiffSum,ih]; omega

theorem cauchy_remainder (h : Nat → Int) (n : Nat) :
    h n - forwardDiffSum h n = h 0 := by rw [cauchy_step_telescope]; omega

#print axioms edge_exact
#print axioms swap_antisymmetry
#print axioms heat_scalars_cleared
#print axioms affine_detector_cleared
#print axioms diagonal_blind
#print axioms replica_radius_cleared
#print axioms odd_removed_factor
#print axioms cauchy_step_telescope
#print axioms cauchy_remainder
end Bgs.ReciprocalOffshell
