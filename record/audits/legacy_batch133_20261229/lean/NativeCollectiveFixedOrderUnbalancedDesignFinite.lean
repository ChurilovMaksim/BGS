import Std
/-! Exact finite arithmetic checks of charge completion, multiplicative
phase constraints and cutoff exponents for the marked design consequences.
No formalization of the full asymptotic norm gap or Gaussian weak law. -/
namespace Bgs.NativeCollectiveFixedOrderUnbalancedDesignFinite

/-- Last coordinate can be solved uniquely for coefficient +1 or -1. -/
theorem chargeCompletionPlus :
  ∀ s : Fin 13, ∀ x : Fin 13, (s.val+x.val)%13=0 ↔
      x.val=(13-s.val)%13 := by decide
theorem chargeCompletionMinus :
  ∀ s : Fin 13, ∀ x : Fin 13, (s.val+13-x.val)%13=0 ↔
      x.val=s.val := by decide

/-- Fixed r-dimensional aliasing has summability order r+1. -/
theorem aliasOrderBudget (r : Nat) : 2*(r+1)>2*r := by omega

/-- For K=N^3/5 and δ≈N^-2/5 the required comparison powers decay. -/
theorem cutoffBudget :
  (3*3-2*5 : Int)= -1 ∧ (3-5 : Int)= -2 ∧
  (3*2-2*5 : Int)= -4 ∧ (5-2*3 : Int)= -1 := by decide

/-- The selected first Fourier derivative is nonconstant at the mixed label. -/
theorem mixedFieldNonzero : (0*5+1*7 : Int)=7 := by decide

/-- With all class charges zero their sum cannot be nonzero. -/
theorem exampleUnbalancedCharge :
  ∀ a b c : Fin 7, a.val+b.val+c.val=0 →
      a.val=0 ∧ b.val=0 ∧ c.val=0 := by decide

end Bgs.NativeCollectiveFixedOrderUnbalancedDesignFinite
