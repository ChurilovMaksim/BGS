import Lean
/-! Real polynomial and finite weighted identities behind the current and strip transfer.
The torus, complex analysis and semiclassical pressure are proved analytically, not here. -/
namespace Bgs.NativeFullPhysicalCurrent

def sm : List Rat → Rat
 | [] => 0
 | x :: xs => x+sm xs

inductive Upper : List Rat → List Rat → Prop
 | nil : Upper [] []
 | cons {x y : Rat} {a b : List Rat} : x≤y → Upper a b → Upper (x::a) (y::b)

theorem finite_sum_le (a b : List Rat) (h : Upper a b) : sm a≤sm b := by
 induction h with
 | nil => simp [sm]
 | cons hab _ ih => simp only [sm]; grind

theorem sum_centered (n : Rat) (acc : List Rat) (s : Rat)
 (zero : sm acc=0) : s+n*sm acc=s := by rw [zero]; grind

theorem centered_variance (m k e : Rat) (up : m≤k*e) :
 m-e*e≤e*(k-e) := by grind

theorem two_ended_current (j v m k e : Rat) (hv : 0≤v)
 (cauchy : j*j≤4*v*(m-e*e)) (op : m≤k*e) :
 j*j≤4*v*e*(k-e) := by
 have hp:=Rat.mul_nonneg hv (show 0≤k*e-m by grind)
 grind

theorem single_mode_turning (c x a : Rat) (ident : a*a+x*x=1) :
 c*c*x*x=c*c*(1-a*a) := by grind

theorem tent_mass : ((8/3:Rat)*(3/2)*(3/2)+1/60)=361/60 := by grind
theorem first_tent_moment : (8/3:Rat)*(3/2)=4 := by grind

theorem square_root_transport (a b e : Rat) (hb : 0≤b) (he : 0≤e)
 (ha : 0≤a) (h : a≤b+e) : a*a-b*b≤2*b*e+e*e := by
 have hp:=Rat.mul_nonneg (show 0≤b+e-a by grind) (show 0≤b+e+a by grind)
 grind

theorem symmetric_lin_cancel (p j h r l : Rat) :
 ((p+j*h+r)+(p-j*h+l))/2-p=(r+l)/2 := by grind

theorem physical_scaling (n t s : Rat) (h : s=n*n*t) (u : Rat) :
 u*s=u*n*n*t := by grind

theorem rank_budget_decomposition (a b d : Rat) (hn : 0≤a) (ha : a+b=d) :
 b≤d := by grind

end Bgs.NativeFullPhysicalCurrent
#print axioms Bgs.NativeFullPhysicalCurrent.finite_sum_le
#print axioms Bgs.NativeFullPhysicalCurrent.sum_centered
#print axioms Bgs.NativeFullPhysicalCurrent.centered_variance
#print axioms Bgs.NativeFullPhysicalCurrent.two_ended_current
#print axioms Bgs.NativeFullPhysicalCurrent.single_mode_turning
#print axioms Bgs.NativeFullPhysicalCurrent.tent_mass
#print axioms Bgs.NativeFullPhysicalCurrent.first_tent_moment
#print axioms Bgs.NativeFullPhysicalCurrent.square_root_transport
#print axioms Bgs.NativeFullPhysicalCurrent.symmetric_lin_cancel
#print axioms Bgs.NativeFullPhysicalCurrent.physical_scaling
#print axioms Bgs.NativeFullPhysicalCurrent.rank_budget_decomposition
