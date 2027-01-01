import Lean

namespace TwistedRootChernoffFinite

-- Finite scaled algebra only: (15/16)(3/5) - 1/2 = 1/16.
theorem positiveChernoffNumerator : 15 * 3 - 8 * 5 = (5 : Nat) := by decide
theorem scaledChernoffMargin (p : Nat) :
    40 * p + 5 * p = 45 * p := by omega
theorem positiveScaledMargin (p : Nat) (hp : 0 < p) :
    40 * p < 45 * p := by omega
theorem twoCenterSeparation (a b L : Nat) (h : a + L ≤ b) :
    L ≤ b - a := by omega
theorem endpointGap (c h L : Nat) (h1 : L ≤ c) (h2 : c + L ≤ h) :
    2 * L ≤ h := by omega
theorem balanceDeterminesLast (x y a b : Int) (h1 : a + x = b) (h2 : a + y = b) :
    x = y := by omega

#print axioms positiveChernoffNumerator
#print axioms scaledChernoffMargin
#print axioms positiveScaledMargin
#print axioms twoCenterSeparation
#print axioms endpointGap
#print axioms balanceDeterminesLast
end TwistedRootChernoffFinite
