import Lean

/-! Finite algebraic kernels for intrinsic filtered rank, the exact late-clock
frame, and the ill-conditioning lower bounds. No Lean proof of the analytic
asymptotics, the arithmetic inputs or the native BGS limit is claimed. -/
namespace Bgs.PhysicalKickTorusIntensityTomographyFinite

/-- Products of positive dates and nonnegative slope losses remain nonnegative,
including when the rival slopes themselves are negative. -/
def loss : List (Int × Int × Int) → Int
  | [] => 0
  | (h, u, v) :: tail => h * (u - v) + loss tail

theorem loss_nonnegative (L : List (Int × Int × Int))
    (ok : ∀ p ∈ L, 0 ≤ p.1 ∧ p.2.2 ≤ p.2.1) : 0 ≤ loss L := by
  induction L with
  | nil => simp [loss]
  | cons p tail ih =>
    rcases p with ⟨h, u, v⟩
    obtain ⟨hh, hv⟩ := ok _ (List.mem_cons_self ..)
    have ht : 0 ≤ loss tail := ih (fun q hq => ok q (List.mem_cons_of_mem _ hq))
    have ht' : 0 ≤ h * (u-v) := Int.mul_nonneg hh (by simpa using Int.sub_nonneg.mpr hv)
    simp [loss]; omega

theorem single_strict_improvement (h u v rest : Int) (hh : 0 < h) (hu : v < u)
    (hr : 0 ≤ rest) : 0 < h*(u-v)+rest := by
  have hp := Int.mul_pos hh (Int.sub_pos.mpr hu); omega

theorem swap_gap (h k a b : Rat) : h*a+k*b-(h*b+k*a)=(h-k)*(a-b) := by grind

theorem successive_greedy_slacks (h k a b : Rat) : h*a-k*b=(h-k)*a+k*(a-b) := by grind

def det3 (a b c d e f g h i : Int) : Int := a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)

/-- Every constant Fourier coefficient of a periodic square Jacobian has a
zero determinant when its three contributing characters sum to zero. -/
theorem torus_constant_term_vanishes (a b c d e f g h i : Int)
    (hx : a+d+g=0) (hy : b+e+h=0) (hz : c+f+i=0) : det3 a b c d e f g h i=0 := by
  have hg : g= -a-d := by omega
  have hk : h= -b-e := by omega
  have hi : i= -c-f := by omega
  rw [hg,hk,hi]; unfold det3; grind

/-- Three affinely independent points in one nonzero support plane yield three
linearly independent rays. This identity allows arbitrary other facet points. -/
theorem flag_minor (c a b d e f g : Int) :
  det3 c a b c d e c f g=c*((d-a)*(g-b)-(e-b)*(f-a)) := by unfold det3; grind

theorem two_opposite_edge_signs (a b u v : Rat) : -(a*u*(-b*v)+(-a*u)*b*v)=2*a*b*u*v := by grind

theorem frame_block (a b c : Rat) : (a-b)^2+(a-c)^2+(b-c)^2=3*(a^2+b^2+c^2)-(a+b+c)^2 := by grind

theorem synchronized_linear_rank_one (h k v w : Rat) : (h*h*v)*(k*k*w)-(h*h*w)*(k*k*v)=0 := by grind

theorem first_two_odd_terms_minor (h k a b c d : Rat) :
 ((h*h)*a+(h^4)*c)*((k*k)*b+(k^4)*d)-((h*h)*b+(h^4)*d)*((k*k)*a+(k^4)*c)=
 ((h^2)*(k^4)-(k^2)*(h^4))*(a*d-b*c) := by grind

theorem directional_hessian (m : Nat) : m+m*(m-1)=m*m := by
  cases m with
  | zero => decide
  | succ n => simp; grind

theorem affine_flag_four_vertex_control : det3 1 4 2 1 1 2 1 2 (-1) ≠ 0 := by decide

/-- The tube argument uses strict sublevel sets, so that continuous minorants
can be integrated on every translated interval without a boundary assumption. -/
theorem strict_tube_threshold (s k e x : Rat) (hs : s ≤ k*e) (hx : 0 < x)
    (h : (k*e)*x < 1) : s*x < 1 := by
  have h' : s*x ≤ (k*e)*x := Rat.mul_le_mul_of_nonneg_right hs (by grind)
  grind

end Bgs.PhysicalKickTorusIntensityTomographyFinite
