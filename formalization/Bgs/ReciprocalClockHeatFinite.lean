import Lean

/-! Finite algebraic kernels for reciprocal-clock heat cancellation.
Scope: signature pairing, graph triangles, first-clock gauge in additive
coordinates, Dirichlet second difference, and scaling identities. The analytic
heat semigroup, Fourier convergence, and identifiability are not formalized. -/
namespace Bgs.ReciprocalClockHeat

def Edge (N n m : Int) : Prop :=
  ∃ i j : Int, 0 ≤ i ∧ i < j ∧ j < N ∧ i - n < 0 ∧ N ≤ j + n ∧ m = n+j-i

theorem first_sole_neighbor (N m : Int) (h : Edge N 1 m) : m = N := by
  obtain ⟨i,j,a,b,c,d,e,f⟩ := h
  omega

theorem long_edge (N n : Int) (hN : 2 ≤ N) (hn : 1 ≤ n) :
    Edge N n (n+N-1) := by
  refine ⟨0,N-1,?_⟩
  omega

theorem second_long_edge (N n : Int) (hN : 3 ≤ N) (hn : 2 ≤ n) :
    Edge N n (n+N-2) := by
  refine ⟨0,N-2,?_⟩
  omega

theorem tail_step (N n d : Int) (_hN : 3 ≤ N) (hn : N ≤ n)
    (hd : 1 ≤ d) (he : d < N) : Edge N n (n+d) := by
  refine ⟨0,d,?_⟩
  omega

theorem no_seam (N n m : Int) (h : Edge N n m) :
    1 ≤ m-n ∧ m-n < N ∧ N+1 ≤ m+n := by
  obtain ⟨i,j,a,b,c,d,e,f⟩ := h
  omega

theorem tail_triangle (N n : Int) (hN : 3 ≤ N) (hn : N ≤ n) :
    Edge N n (n+1) ∧ Edge N n (n+2) ∧ Edge N (n+1) (n+1+1) := by
  refine ⟨tail_step N n 1 hN hn (by omega) (by omega), ?_, ?_⟩
  · exact tail_step N n 2 hN hn (by omega) (by omega)
  · exact tail_step N (n+1) 1 hN (by omega) (by omega) (by omega)

theorem two_shore_exponents (M n i j : Int) (h : M=n+j-i) :
    i+M = j+n ∧ j-M = i-n := by omega

theorem casimir_square (M n i j : Int) (h : M=n+j-i) :
    (i+M)^2+(j-M)^2-i^2-j^2 = 2*M*n := by
  subst M
  grind

theorem detailed_balance_cleared (t A m n : Int) :
    A*m + (t*m + A)*n = A*n + (t*n + A)*m := by grind

theorem first_gauge_log (N T A x : Int) :
    (-A + (x-T)*N - A*N) + A*N + T*N + A = x*N := by grind

theorem triangle_constraint (N i j k li lj lk ti tj tk : Int)
    (h1 : N*(lj-li)=i*j*(tj-ti)) (h2 : N*(lk-lj)=j*k*(tk-tj))
    (h3 : N*(li-lk)=k*i*(ti-tk)) :
    i*j*(tj-ti) + j*k*(tk-tj) + k*i*(ti-tk)=0 := by
  rw [← h1, ← h2, ← h3]
  grind

theorem min_second_diff (p k : Int) :
    min (p+1) k - 2*min p k + min (p-1) k = if p=k then -1 else 0 := by
  by_cases h : p=k
  · subst k
    simp [Int.min_def]; split <;> omega
  · simp [Int.min_def,h]; split <;> split <;> split <;> omega

theorem green_rearrange (d E g lo hi b : Int)
    (h1 : d*E=b+d*g) (h2 : hi-2*g+lo = -b) :
    d*g-(hi-2*g+lo)=d*E := by omega

theorem clock_contrast_cleared (q : Int) :
    2 - (1-q)*(2+q) = q+q^2 := by grind

theorem replica_scale_cleared (K n t : Int) :
    (K*t)*n=t*(K*n) := by grind

#print axioms first_sole_neighbor
#print axioms long_edge
#print axioms second_long_edge
#print axioms tail_step
#print axioms no_seam
#print axioms tail_triangle
#print axioms two_shore_exponents
#print axioms casimir_square
#print axioms detailed_balance_cleared
#print axioms first_gauge_log
#print axioms triangle_constraint
#print axioms min_second_diff
#print axioms green_rearrange
#print axioms clock_contrast_cleared
#print axioms replica_scale_cleared
end Bgs.ReciprocalClockHeat

