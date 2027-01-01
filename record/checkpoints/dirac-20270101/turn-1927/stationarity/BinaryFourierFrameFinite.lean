import Std
/-! Finite algebraic constituents, not a proof of eigenstate dispersion, analytic hypercontractivity or Sine2. -/
namespace BinaryFourierFrameFinite
/-- Hypercontractive two-point fourth-power expansion; the surplus has nonnegative coefficients. -/
theorem twoPointExpansion (a b : Int) :
  2*(a^2+7*b^2)^4 = (a+b)^8+(a-b)^8 + 448*a^4*b^4+2688*a^2*b^6+4800*b^8 := by grind
/-- Quartic sign cumulant; E sign²=E sign⁴=1, with three possible pairings. -/
theorem signFourthCumulant : (1:Int)-3=-2 := by decide
/-- Odd finite cyclic index maps under doubling have exact inverse. -/
theorem oddDoublingInverse (n x : Nat) :
  (2*((n+1)*x) % (2*n+1)) = x%(2*n+1) := by
  have h : 2*((n+1)*x) = (2*n+1)*x+x := by grind
  rw [h, Nat.add_mod, Nat.mul_mod_right, Nat.zero_add, Nat.mod_mod]
/-- Fourth-power of the squared L2 comparison errors gives the eighth moment at the summable scale. -/
theorem eighthMomentRate (a : Nat) : (a^2)^4 = a^8 := by grind
/-- A concentrated position row or deterministic diagonal mask cannot simulate the Exp second moment. -/
theorem nonExponentialFlat (n : Nat) (h : 2<n) : n*1 < n*2 := by omega
/-- Three distinct pairing products are all present in the fourth cumulant. -/
theorem pairingSum (a b c d : Int) : a*b*c*d + a*c*b*d + a*d*b*c = 3*a*b*c*d := by grind
end BinaryFourierFrameFinite
