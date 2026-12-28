import Std

/-! Exact finite arithmetic guards for the long polar Fourier improvement.
No formalization of analytic strip maps, matrix logarithms, or op-norm gap. -/
namespace Bgs.NativeEqualOffsetPolarFourierGapFinite

/-- The selected primitive Fourier phases differ by exactly one integer. -/
theorem secondPrimitivePhase :
  ((-1)*0-(-1)*1 : Int)=1 := by decide

/-- Multiplication of isolated primitive Weyls needs no commutator scaling. -/
theorem firstPrimitiveSum :
  ((-1)+1 : Int)=0 ∧ ((-1)+0 : Int)= -1 := by decide

theorem secondPrimitiveSum :
  (1-1 : Int)=0 ∧ (1+0 : Int)=1 := by decide

/-- Exact averaging cost: summing N conjugations with each defect at most N B
costs at most N squared B (cleared normalization). -/
theorem polarAveragingBudget (N B : Nat) :
    N*(N*B) = N^2*B := by
  rw [Nat.pow_two, Nat.mul_assoc]

/-- First average + second average + primitive Weyl Poincaré
cost three powers of N; squaring the norm loss costs six. -/
theorem improvedNormExponent : (1+1+1 : Nat)*2 =6 := by decide

/-- Explicit tiny nearby-log bound arithmetic (cleared decimal denominator).
20*2*10^14*10^-80 = 4*10^-65. -/
theorem nearbyPolarLogMargin :
    (20 : Nat)*2*10^14 = 4*10^15 := by decide

end Bgs.NativeEqualOffsetPolarFourierGapFinite

