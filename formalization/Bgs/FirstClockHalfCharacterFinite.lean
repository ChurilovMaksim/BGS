import Std

/-! Exact finite cleared-denominator guards for the first-clock native
half-character sign/magnitude theorem. No stationary phase, irrationality,
Chebyshev dynamics or limiting quantum statement is formalized here. -/
namespace Bgs.FirstClockHalfCharacterFinite

theorem radicalArguments : 49788 < 100000 := by decide

theorem radicalBounds :
    499^2 * 4001 < (1000:Nat)^3 ∧
    (1000:Nat)^3 < 501^2 * 3999 := by decide

theorem derivativeBounds :
    4 * (4001:Nat)^3 * 100 < 161^2 * 1000^3 ∧
    159^2 * (1000:Nat)^3 < 4 * 3999^3 * 100 := by decide

theorem centreGap :
    21918 * (1000:Nat) * 161 < 4 * 499 * 10 * 176800 := by decide

theorem oscillationBudget :
    4 * 501 * 10 * (1200:Nat) < 152 * 1000 * 159 := by decide

theorem signedFloor :
    10956 * (1000:Nat) * 161 * 159 + 4 * 501 * 10 * 24 * 161
      < 2 * 499 * 10 * 176800 * 159 := by decide

-- The polynomial derivative estimate has strictly expanding slope on the
-- required small omega-limit interval, and its coefficient gives a nonzero width.
theorem chebyshevMargin :
    41 * 41 * (41*41-1) = (941360:Nat) * 3 ∧
    20 * (50000:Nat) + 941360 < 41 * 50000 ∧
    1000 * 161 * (50000:Nat) < 96 * 499 * 10 * 20000 := by decide

theorem transportConstant : (28:Nat) * 2 * 125 * 3 = 21000 := by decide

-- Ordinary fixed-point raw winding has exactly the four distinct colors.
def color (a b : Int) : Int × Int := ((a - 2*b) % 2, (-a+b) % 2)
theorem colors :
    color 0 0 = (0,0) ∧ color 0 1 = (0,1) ∧
    color 1 0 = (1,1) ∧ color 1 1 = (1,0) := by decide

#print axioms radicalBounds
#print axioms derivativeBounds
#print axioms centreGap
#print axioms oscillationBudget
#print axioms signedFloor
#print axioms chebyshevMargin
#print axioms transportConstant
#print axioms colors
end Bgs.FirstClockHalfCharacterFinite
