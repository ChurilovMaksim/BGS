import Lean.Elab.Tactic.Omega

namespace Bgs.NativeThirdClockCubic
set_option maxRecDepth 20000
set_option maxHeartbeats 10000000
abbrev Point := Int × Int
def step (z : Point) : Point := ((3*z.1-4*z.2)%14,(-2*z.1+3*z.2)%14)
def grid : List Point := (List.range 14).flatMap (fun x =>(List.range 14).map (fun y => (Int.ofNat x,Int.ofNat y)))
def third (z : Point) : Point := step (step (step z))
theorem actual_grid : grid.length=196 ∧ (grid.all (fun z => decide (third z = z)))=true ∧
  (grid.filter (fun z => decide (step z = z))).length=4 := by decide

theorem collision_identification_counts : 64*3+4 = (196:Nat) ∧
  2222+8+46+2=68*67/2 ∧ 64*9+4=580 ∧ 580=4*145 := by decide

theorem cycle_gram_constants :
  (98+1323+1160+56:Nat)=2637 ∧ 2637*392=293*(98*36) ∧
  49+145-14=9*(20:Nat) ∧ (6*7+12)*14=3*(7*36:Nat) := by decide

theorem mean_bounds : ((2*15*196*10^7):Nat)<10^12 ∧ 37*7*10^12*10^10<10^80 := by decide
end Bgs.NativeThirdClockCubic
#print axioms Bgs.NativeThirdClockCubic.actual_grid
#print axioms Bgs.NativeThirdClockCubic.collision_identification_counts
#print axioms Bgs.NativeThirdClockCubic.cycle_gram_constants
#print axioms Bgs.NativeThirdClockCubic.mean_bounds
