import Std
/-! Finite algebraic kernels only. This file does not formalize the
classical invariant measure, analytic Weyl calculus or logarithmic gap. -/
namespace Bgs.NativeCollectiveAllFixedOrderLogarithmicGapFinite

def absZ (a : Int) : Int := if 0 ≤ a then a else -a

/-- The eigenvalue absolute-value map used in the HS dilation comparison is
1-Lipschitz. -/
theorem absLipschitz (a b : Int) : absZ (absZ a - absZ b) ≤ absZ (a-b) := by
  unfold absZ
  repeat' split <;> omega

/-- After applying the dilation, the two identical HS off-diagonal terms
give a factor of 2. -/
theorem dilationBudget (a b : Nat) (h : a=b) : a+b=2*a := by omega

/-- A pair Dirichlet gap 2γ and dilation-square factor 2 imply an arbitrary
spectator Dirichlet gap at least γ/2, in denominator-free arithmetic. -/
theorem stableGap (gamma loss : Nat) (h : 2*gamma≤4*loss) : gamma≤2*loss := by omega

/-- Fixing all but one label in a linear congruence leaves one free solved
coordinate, hence the standard counting power step. -/
theorem congruenceCount (n k : Nat) : n^(k+1)=n^k*n := by rw [Nat.pow_succ]

/-- Open moment product first reaches the monitor and has d−1 remaining
transfers, supplying floor((d−1)/2) two-step gap factors. -/
theorem pairedSteps (d : Nat) : 2*((d-1)/2)≤d-1 ∧ d-1≤2*((d-1)/2)+1 := by omega
end Bgs.NativeCollectiveAllFixedOrderLogarithmicGapFinite
#print axioms Bgs.NativeCollectiveAllFixedOrderLogarithmicGapFinite.absLipschitz
#print axioms Bgs.NativeCollectiveAllFixedOrderLogarithmicGapFinite.dilationBudget
#print axioms Bgs.NativeCollectiveAllFixedOrderLogarithmicGapFinite.stableGap
#print axioms Bgs.NativeCollectiveAllFixedOrderLogarithmicGapFinite.congruenceCount
#print axioms Bgs.NativeCollectiveAllFixedOrderLogarithmicGapFinite.pairedSteps
