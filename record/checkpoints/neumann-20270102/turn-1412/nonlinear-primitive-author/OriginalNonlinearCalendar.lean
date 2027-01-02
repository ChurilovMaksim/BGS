import Std
/-! Finite algebraic kernels for the nonlinear initial and terminal calendar
chart. Global dynamical transport and the rough face bound are proved in prose. -/
namespace Bgs.OriginalNonlinearCalendar

structure RectChart where
  x : Rat
  b : Rat
deriving DecidableEq

def slide (u s : Rat) (z : RectChart) : RectChart := ⟨u*z.x,s*z.b⟩
def bar (z : RectChart) : Rat := z.x*z.b

theorem two_transport_preserves_flux (u s : Rat) (h:u*s=1) (z : RectChart) :
 bar (slide u s z)=bar z := by simp only [bar,slide];grind

theorem actual_three_middle_points_pull_to_same_input (V U v a b r c : Rat)
 (hVU:V*U=v) (hUc:U*c=1) :
 slide U c ⟨V*a*r,U*b⟩ = ⟨v*a*r,b⟩ := by
 simp only [slide];congr 1 <;> grind

theorem genuine_three_middle_points_crossing (V U v a b c : Rat)
 (hVU:V*U=v) (hUc:U*c=1) :
 slide U c ⟨V*a,U*b⟩ = ⟨v*a,b⟩ := by
 simp only [slide];congr 1 <;> grind

theorem terminal_rescaling_interchanges_input_magnifications (R r Ninv v u y : Rat)
 (h : R*v*Ninv=1) :
 R*(v*u*Ninv*r)=u*r ∧ (v*Ninv)*(R*y*Ninv)=y*Ninv := by constructor <;> grind

theorem product_jacobian_one (v vinv : Rat) (h:v*vinv=1) (u y : Rat) :
 (v*u)*(vinv*y)=u*y := by grind

def S (f : Int → Int) (a : Int) : Nat → Int
 | 0 => 0
 | n+1 => S f a n+f (a+(n:Int))

theorem exact_calendar_boundary (f : Int → Int) (a:Int) (n:Nat) :
 S (fun j => f j-f (j+1)) a n=f a-f (a+(n:Int)) := by
 induction n with
 | zero => simp [S]
 | succ n ih =>
   simp only [S, ih, Int.natCast_succ]
   have hh : a+(n:Int)+1 = a+((n:Int)+1) := by omega
   rw [hh];omega

theorem actual_signed_hinge_budget (r s d j L : Int) (hr:1000*r≥503*L)
 (hs:1000*s≥503*L) (hd:100*d≤49*L) (hj:2*j≤L) (hp:L≥0) :
 (r+s-d-j+1)>0 := by omega

theorem both_true_flags_have_positive_overhang (s d L : Int)
 (hs:1000*s≥503*L) (hd:100*d≤49*L) (hp:L>0) : s-d>0 := by omega

theorem rough_initial_boundary_budget :
 min ((99:Rat)/100*(49699/100000)) (99/100-49701/100000)>492/1000 := by native_decide
theorem physical_root_sum_exponent :
 (492:Rat)/1000-245002/1000000=246998/1000000 := by native_decide
theorem full_hinge_positive_slack :
 (492:Rat)/1000-2*(245002/1000000)>1/1000 := by native_decide

#check actual_three_middle_points_pull_to_same_input
#check terminal_rescaling_interchanges_input_magnifications
#check exact_calendar_boundary
end Bgs.OriginalNonlinearCalendar
