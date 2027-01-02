import Std
namespace FiveSheetBareMemory
open Lean.Grind
section Products
variable {R : Type} [Ring R]
/-- Two consecutive traversals after moving only the interleaved bare factor, with no free-independence axiom. -/
theorem two_conjugates (x b bi : R) (h : bi*b=1) :
 (x*b)*(x*b)=x*(b*x*bi)*(b*b) := by
  calc _ = x*b*x*(bi*b)*b := by rw [h]; grind
       _ = _ := by grind
/-- Moving through an additional bare step conjugates the WHOLE previous transport. -/
theorem conjugate_one_more (b bi x y : R) (h : bi*b=1) :
  b*(x*y)*bi=(b*x*bi)*(b*y*bi) := by
  calc _ = b*x*(bi*b)*y*bi := by rw [h]; grind
       _ = _ := by grind
theorem grade_restore (bl bli f : R) (h : bli*bl=1) : bli*(bl*f)=f := by
  calc _ = (bli*bl)*f := by grind
       _ = _ := by rw [h]; grind
end Products
theorem full_five_root_clock (j k t : Int) :
 (j+k)*t=j*t+k*t := by grind
theorem five_pair_gap (j l : Nat) (h0 : j<l) (h1 : l<5) : (l-j)%5≠0 := by omega
theorem zero_and_wrap (j : Nat) : (j+5)%5=j%5 := by omega
def qp (a b c x y : Int) := c*x*x-2*a*x*y-b*y*y
theorem reversal_phase (a b c u v : Int) : qp a b c (-u) (-v)=qp a b c u v := by
 unfold qp; grind
theorem symplectic_chirp_completing (a b c x y u v : Int) :
 2*(qp a b c x y+qp a b c (x-u) (y-v)) - qp a b c (2*x-u) (2*y-v)
  = qp a b c u v := by unfold qp; grind
theorem c0_isolated_weight : (9:Nat)^2=81 ∧ (20:Nat)^2=400 := by decide
theorem native_memory_floor : (3240000:Nat)-1650797=1589203 := by decide
/-- The nonfree gap is strictly larger than 387/1000 already at the *smallest* permitted q. -/
theorem fortyone_gap : (1589203:Int)*41-1650797>387*4000*41 := by decide
theorem growing_depth_gap (q : Int) (h : q≥41) :
  1589203*q-1650797>387*4000*q := by omega
theorem same_phase_total (x z : Int) : 81*x+81*x+z=162*x+z := by grind
theorem fine_scale_l2 (q x : Int) : (q*x)^2=q^2*x^2 := by grind
#print axioms two_conjugates
#print axioms conjugate_one_more
#print axioms five_pair_gap
#print axioms symplectic_chirp_completing
#print axioms growing_depth_gap
end FiveSheetBareMemory
