import Lean

namespace Bgs.NativePartialQuadrature

/-- Integer endpoint for the perturbative range at the literal coupling. -/
theorem literal_endpoint :
    (7 : Nat)^(3*56) * 57 < 10^144 ∧
    10^144 < (7 : Nat)^(3*57) * 58 := by decide

/-- Finite rational margins only: the chronological trace-norm lemma,
the Weyl phase computation and the trigonometric enclosures are external
to this guard. -/
def errNum : Nat := 2 * (100620 * 10^8 + 2033900) + 7 * 121
def errDen : Nat := 7 * 10^16

theorem certified_error_budget :
    10^6 * errNum < 288 * errDen ∧
    10^4 * 14496 * errNum < 122 * 343 * errDen ∧
    10^5 * 14496 * errNum + 43 * 343 * errDen < 1263 * 343 * errDen := by decide

end Bgs.NativePartialQuadrature
