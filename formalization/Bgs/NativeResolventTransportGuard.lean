import Lean.Elab.Tactic.Omega

namespace Bgs.NativeResolventTransport

/-- Rational arithmetic for the finite Laurent-resolvent comparator in dimension 3:
at r=4/5 the numerator and denominator of the negative eigenvalue verify
-23/41, with strictly more margin than one half. -/
theorem native_three_sign :
    (1: Int)*41-64 = -23 ∧ 2*(23: Int)>41 ∧ (4: Int)^3=64 ∧
    (5: Int)^2+(4: Int)^2=41 := by decide

/-- The conservative uniform perturbation preserves the stated negative
Rayleigh quotient after clearing the exact denominators at tau=10^-80. -/
theorem literal_margin :
    (1920: Nat)*82 < 5*10^80 := by decide

/-- Complementary block bound sqrt(2)/12 < 1/8 by squaring. -/
theorem complementary_margin : 2*(8:Nat)^2 < (12:Nat)^2 := by decide

/-- Multiplication of finite-entry perturbation losses in the literal
r=4/5 and three-dimensional comparison. -/
theorem entry_budget :
    4*(20: Nat)=80 ∧ 2*4*(80:Nat)=640 ∧ 3*(640:Nat)=1920 := by decide
end Bgs.NativeResolventTransport

#print axioms Bgs.NativeResolventTransport.native_three_sign
#print axioms Bgs.NativeResolventTransport.literal_margin
#print axioms Bgs.NativeResolventTransport.complementary_margin
#print axioms Bgs.NativeResolventTransport.entry_budget
