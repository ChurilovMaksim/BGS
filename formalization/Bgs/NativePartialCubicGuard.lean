import Lean

namespace Bgs.NativePartialCubic

/-- Cleared square of the stated bound on literal kappa at n=59. -/
theorem literal_endpoint :
    (7 : Nat)^(3*59) * 10^18 < 6183^2 * 10^160 ∧
    6183^2 * 10^160 < (7 : Nat)^(3*60) * 10^18 := by decide

def errNum (b : Nat) : Nat :=
  2*(11*6183*10^9 + 49*60*b^2*6183^2) + 7*121*6183^2
def errDen : Nat := 7*10^18
def wNum (a : Nat) : Nat := 16*a^2
def weightedNum : Nat :=
  wNum 19*(errNum 62+errNum 93) +
  wNum 31*(errNum 68+errNum 86) +
  wNum 43*(errNum 74+errNum 80)

/-- Arithmetic budgets only; no formalization of the underlying
chronological or congruence estimates. -/
theorem endpoint_budgets :
    10^6 * errNum 93 < 298 * errDen ∧
    1000 * weightedNum < 9 * 49^2 * errDen ∧
    10^5 * weightedNum + 363 * 49^2 * errDen <
      1263 * 49^2 * errDen := by decide

end Bgs.NativePartialCubic
