import Std

/-! Finite algebra/arithmetic guards of native relative K entropy argument.
These do not formalize probability, Pinsker, infinite tails, Gibbs, or ergodicity. -/
namespace Bgs.NativeRelativeKFinite

/-- XOR hidden fiber bit: simultaneous complementation of both input bits preserves the factor. -/
theorem xorComplements (a b : Bool) : (!a ^^ !b) = (a ^^ b) := by
  cases a <;> cases b <;> decide

/-- Knowing one bit and its XOR image recovers the other. -/
theorem xorRecovery (a b : Bool) : (a ^^ (a ^^ b)) = b := by
  cases a <;> cases b <;> decide

/-- Finite entropy addition arithmetic: deficit of a shore conditional rate
cannot exceed total deficit when the other shores' entropy is subadditive. -/
theorem oneShorePenalty (total cap others othersCap chosen chosenCap : Int)
    (ht : total = others + chosen) (hc : cap = othersCap + chosenCap)
    (ho : others ≤ othersCap) :
    chosenCap - chosen ≤ cap - total := by omega

/-- Finite chain-length bookkeeping for a bilateral word starting at -M. -/
theorem bilateralLength (M l : Int) :
    l - (-M) + 1 = M+l+1 := by omega

/-- A zero total nonnegative deficit forces each nonnegative term to vanish. -/
theorem zeroTotalPenalty (a b : Int) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h : a+b=0) : a=0 ∧ b=0 := by omega

end Bgs.NativeRelativeKFinite

