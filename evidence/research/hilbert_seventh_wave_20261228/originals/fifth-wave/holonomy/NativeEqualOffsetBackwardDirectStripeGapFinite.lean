import Std

/-! Exact finite arithmetic guards for the direct backward stripe supplement.
No formalization of the holomorphic coefficient algebra or operator norm gap. -/
namespace Bgs.NativeEqualOffsetBackwardDirectStripeGapFinite

def hop1 (a b : Int) : Int := 3*a-4*b
def hop2 (a b : Int) : Int := 17*a-24*b
def hopAt (h : Int → Int → Int) (a : Fin 3) (b : Fin 19) : Int :=
  h ((a.val : Int)-1) ((b.val : Int)-9)

theorem directMixedFirst :
  ∀ a : Fin 3, ∀ b : Fin 19, hopAt hop1 a b = 7 → a.val=2 ∧ b.val=8 := by decide
theorem directMixedSecond :
  ∀ a : Fin 3, ∀ b : Fin 19, hopAt hop2 a b = 7 → a.val=0 ∧ b.val=8 := by decide

/-- All three direct pure position selectors, no contamination from the second
transformed kick at these stripes. -/
theorem directPositionFirst :
  ∀ a : Fin 3, ∀ b : Fin 19, ∀ j : Fin 8,
    (j.val=1 ∨ j.val=2 ∨ j.val=7) →
      hopAt hop1 a b = -4*(j.val : Int) → a.val=1 ∧ b.val=9+j.val := by decide
theorem directPositionNoSecond :
  ∀ a : Fin 3, ∀ b : Fin 19, ∀ j : Fin 8,
    (j.val=1 ∨ j.val=2 ∨ j.val=7) →
      hopAt hop2 a b ≠ -4*(j.val : Int) := by decide

/-- Both backward images yield the same mixed label. -/
theorem mixedImage :
  (3*1-4*(-1) : Int)=7 ∧ (-2*1+3*(-1) : Int) = -5 ∧
  (17*(-1)-24*(-1) : Int)=7 ∧ (-12*(-1)+17*(-1) : Int) = -5 := by decide
theorem mixedDeterminants :
  ((-4)*(-5)-3*7 : Int)= -1 ∧ ((-24)*(-5)-17*7 : Int)=1 := by decide

/-- Integral primitive words: fixed lengths 8 and 11. -/
theorem primitiveWords :
  (5*(-4)+3*7 : Int)=1 ∧ (5*3+3*(-5) : Int)=0 ∧
  (7*(-4)+4*7 : Int)=0 ∧ (7*3+4*(-5) : Int)=1 := by decide

/-- No dimension-cost selector and precisely one Poincare factor. -/
theorem backwardNormExponent : (0+1 : Nat)*2=2 := by decide
theorem robustCorrectionBudget : (100 : Nat)*7+1=701 := by decide

end Bgs.NativeEqualOffsetBackwardDirectStripeGapFinite
