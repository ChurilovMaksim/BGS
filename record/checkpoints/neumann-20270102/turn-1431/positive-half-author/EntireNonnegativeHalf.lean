import Std
/-! Exact discrete half-line boundary, transverse mixed-derivative algebra, and
native rate-budget kernels for source 806af14a. Analytic regularity, dynamics
and transfer estimates are proved in the source; these finite kernels are not
a formalization of the whole infinite-dimensional theorem. -/
namespace Bgs.EntireNonnegativeHalf

def hinge (r s k : Int) : Int := max (r+s-k+1) 0

def atLeast (r k:Int) : Int := if r≥k then 1 else 0
def atLevel (r k:Int) : Int := if r=k then 1 else 0

theorem interior_hinge (r s k:Int) :
 hinge r s k-hinge (r-1) s k-hinge r (s-1) k+hinge (r-1) (s-1) k=atLevel (r+s) k := by
 simp only [hinge,atLevel];split <;> omega
theorem one_axis (s k:Int) : hinge 0 s k-hinge 0 (s-1) k=atLeast s k := by
 simp only [hinge,atLeast];split <;> omega
theorem other_axis (r k:Int) : hinge r 0 k-hinge (r-1) 0 k=atLeast r k := by
 simp only [hinge,atLeast];split <;> omega
theorem intersection (k:Int) : hinge 0 0 k=max (1-k) 0 := by
 simp [hinge];omega

def sumF (f:Nat → Int) : Nat → Int
 | 0 => 0
 | n+1 => sumF f n+f n

theorem one_sided_abel (w p:Nat → Int) (n:Nat) :
 sumF (fun k => w k*(p k-p (k+1))) (n+1)
 = w 0*p 0+sumF (fun k => (w (k+1)-w k)*p (k+1)) n-w n*p (n+1) := by
 induction n with
 | zero => simp [sumF];grind
 | succ n ih =>
   change sumF (fun k => w k*(p k-p (k+1))) (n+1)
     + w (n+1)*(p (n+1)-p (n+2)) =
     w 0*p 0+(sumF (fun k => (w (k+1)-w k)*p (k+1)) n
       +(w (n+1)-w n)*p (n+1))-w (n+1)*p (n+2)
   rw [ih]
   grind

structure TwoVector where
  x : Rat
  y : Rat
deriving DecidableEq

def det2 (v w:TwoVector) : Rat := v.x*w.y-v.y*w.x

/- Distributional mixed commutation, projected onto both frame covectors. -/
theorem first_transverse_speed (v w c:TwoVector) (dv dw:Rat)
 (hx: dv*v.x-dw*w.x=c.x) (hy: dv*v.y-dw*w.y=c.y) :
 dv*det2 v w=det2 c w := by simp only [det2];grind
theorem second_transverse_speed (v w c:TwoVector) (dv dw:Rat)
 (hx: dv*v.x-dw*w.x=c.x) (hy: dv*v.y-dw*w.y=c.y) :
 -dw*det2 v w=det2 v c := by simp only [det2];grind

theorem mixed_product (a au av auv b bu bv buv:Rat) :
 (a+au+av+auv)*(b+bu+bv+buv) -(a+au)*(b+bu) -(a+av)*(b+bv)+a*b
 = auv*(b+bu+bv+buv)+(a+au+av)*buv+au*bv+av*bu := by grind

theorem genuine_positive_calibration (q a b s:Rat) (h1:q*a=b) (h2:s*s=q) :
 (s*a)*(s*a)=a*b := by grind

theorem exact_past_future_cut_cancellation (fz fp fq:Rat) :
 (-fz+fp)+(fz-fq)-(fp-fq)=0 := by grind

theorem true_two_face_rate : 2*(99:Rat)/100-1=98/100 := by native_decide
theorem native_harmonic_mild_growth_budget :
 (985:Rat)/1000>98/100 ∧ (985:Rat)/1000<99/100 := by native_decide
theorem per_slip_antidiagonal_margin :
 (196:Rat)/100-(97/100+98/100*(97/100+2/100))*(1000006/1000000)>197/10000 := by native_decide
theorem lower_actual_endpoint_margin :
 (98:Rat)/100-(97/100)*(1000006/1000000)>999/100000 := by native_decide
theorem tilted_complex_error_margin :
 1-(97:Rat)/100*(1000006/1000000)>2999/100000 := by native_decide
theorem strict_after_all_logarithms :
 min ((197:Rat)/10000) (999/100000) > 8/1000 := by
 native_decide
#check interior_hinge
#check one_sided_abel
#check first_transverse_speed
#check mixed_product
#check per_slip_antidiagonal_margin
end Bgs.EntireNonnegativeHalf
