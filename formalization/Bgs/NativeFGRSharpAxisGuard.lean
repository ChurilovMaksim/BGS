import Lean.Elab.Tactic.Omega
namespace Bgs.NativeFGRSharpAxis
/-- The expanded shell-size estimate, with the common 4d summand retained. -/
theorem shell_ratio (d : Nat) (hd : 1 ≤ d) :
 (8*(d*d)+4*d)+4*d ≤ (8*(d*d)+4*(d*d))+4*d :=
  Nat.add_le_add_right (Nat.add_le_add_left (Nat.mul_le_mul_left 4 (Nat.le_mul_of_pos_left d hd)) _) _
theorem annular_constants : 4*(3+18)=84 ∧ 84*(1+2*18)=3108 ∧ 3108<3200 ∧ 3200*20000=64000000 := by decide
theorem relative_gap : 2*128000000 < (10:Nat)^9 ∧ 14*10^6*128000000*1000 = 1792*(10:Nat)^15 := by decide
end Bgs.NativeFGRSharpAxis
#print axioms Bgs.NativeFGRSharpAxis.shell_ratio
#print axioms Bgs.NativeFGRSharpAxis.annular_constants
#print axioms Bgs.NativeFGRSharpAxis.relative_gap
