import Std
/-! Exact finite kernels for the physical two-calendar proof. The hard-edge
analysis, improper Fourier integral, W6 comparison and fixed-date stationary
phase are analytic arguments in the paper, not imported as Lean axioms. -/
namespace Bgs.NativeDoubleCalendar

def isum (f : Int → Int) (a : Int) : Nat → Int
 | 0 => 0
 | n+1 => isum f a n + f (a+(n:Int))

theorem telescoping (f : Int → Int) (a : Int) (n : Nat) :
 isum (fun t => f t - f (t+1)) a n = f a - f (a+(n:Int)) := by
 induction n with
 | zero => simp [isum]
 | succ n ih =>
   simp only [isum, ih, Int.natCast_succ]
   have hh : a+(n:Int)+1 = a+((n:Int)+1) := by omega
   rw [hh]; omega

theorem weighted_telescoping (f : Int → Int) (a : Int) (n : Nat) :
 isum (fun t => t*(f t - f (t+1))) a n =
 (a-1)*f a - (a+(n:Int)-1)*f (a+(n:Int)) + isum f a n := by
 induction n with
 | zero => simp [isum]
 | succ n ih =>
   simp only [isum, ih, Int.natCast_succ]
   have hh : a+(n:Int)+1 = a+((n:Int)+1) := by omega
   rw [hh]; grind

def hinge (z : Int) : Int := max (z+1) 0

theorem exact_second_hinge_difference (z : Int) :
 hinge z - 2*hinge (z-1) + hinge (z-2) = if z=0 then 1 else 0 := by
 unfold hinge; split <;> omega

theorem active_half_hinge (r s d j : Int) (h : d+j-1 ≤ r+s) :
 hinge (r+s-d-j) = r+s-d-j+1 := by unfold hinge; omega

theorem adjacent_unstable_shell (v v' a' inner rho : Rat)
 (h : v = v'*rho) (hi : a'=rho*inner) : v*inner=v'*a' := by
 rw [h,hi]; grind

theorem adjacent_stable_shell (v v' b' inner rho : Rat)
 (h : v = v'*rho) (hi : b'=rho*inner) : v*inner=v'*b' := by
 rw [h,hi]; grind

theorem half_density_determinant (r : Rat) :
 (r-1)^2 = r^2 - 2*r + 1 := by grind

def sigma (u v q p : Int) : Int := u*p-v*q
def lq (q p : Int) := 3*q-4*p
def lp (q p : Int) := -2*q+3*p
theorem true_symplectic (x y u v : Int) :
 sigma (lq x y) (lp x y) (lq u v) (lp u v)=sigma x y u v := by
 simp only [sigma,lq,lp]; grind

theorem deck_integral_parity (h k : Int) :
 lq h k * lp h k - h*k=2*(-3*h^2+8*h*k-6*k^2) := by
 simp only [lq,lp]; grind

/-- Twice the action change for translating a genuine bare lifted edge.
 After division by two the last term is integral, proved just above. -/
theorem lifted_edge_difference (q p h k : Int) :
 (lq (q+h) (p+k))*(lp (q+h) (p+k))-(q+h)*(p+k)
 - ((lq q p)*(lp q p)-q*p) =
 2*((lp h k)*(lq q p)-k*q)+(lq h k)*(lp h k)-h*k := by
 simp only [lq,lp];grind

theorem odd_final_return_action (q p h k : Int) :
 (q+h)*(p+k)-q*p-2*k*q=h*k+sigma h k q p := by
 simp only [sigma];grind

/-- Four true fixed-point actions in units of one quarter; coordinates in halves. -/
def quarterAction (q p : Int) : Int :=
 let wq := q-2*p
 let wp := -q+p
 (2*wq*wp + sigma wq wp q p)%4

theorem literal_four_refinements :
 [quarterAction 0 0,quarterAction 0 1,quarterAction 1 0,quarterAction 1 1]=[0,2,3,3] := by decide

theorem genuine_negative_half_phase (j : Int) : (2*(2*j+1))%4=2 := by omega

theorem positive_budget (r s d : Int) (h : 2*d≤s) :
 (d+r)+max d (s-d)=r+s := by omega

theorem hard_face_cone_margin : (141:Rat)/100*(141/100)*(1-(96/100)^2/2)/(584/100)^5 > 15/100000 := by native_decide
theorem physical_negative_placements_margin : (15:Rat)/100000*(25/16)>23/100000 := by native_decide
theorem split_core_margin : (99:Rat)/100-(2+99/100)/4=97/400 := by native_decide
theorem split_tail_margin : (99:Rat)/400>24/100 := by native_decide
theorem growing_weight_budget : (97:Rat)/400 - 50001/1000000>19/100 := by native_decide
theorem trace_square_budget : (18:Rat)/100 - 50001/1000000>12/100 := by native_decide

#check weighted_telescoping
#check exact_second_hinge_difference
#check lifted_edge_difference
#check hard_face_cone_margin
end Bgs.NativeDoubleCalendar
