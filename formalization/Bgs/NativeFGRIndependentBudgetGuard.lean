import Lean.Elab.Tactic.Omega
namespace Bgs.NativeFGRIndependentBudget
theorem original_remainder : (3*(84+42+1764)+1)*15^3 = 3*6379875 ∧ 6379875 < 7000000 ∧ 225*43 < 2*5000 := by decide
theorem original_strict : 14*10^6*80000*1000 < (10:Nat)^16 ∧ 5001^2*80000*1000 < (10:Nat)^32 := by decide
theorem three_exact_sign : 63 < 49383*50 ∧ 49383*50+63=2469213 ∧ 49383*50-63=2469087 := by decide
end Bgs.NativeFGRIndependentBudget
#print axioms Bgs.NativeFGRIndependentBudget.original_remainder
#print axioms Bgs.NativeFGRIndependentBudget.original_strict
#print axioms Bgs.NativeFGRIndependentBudget.three_exact_sign
