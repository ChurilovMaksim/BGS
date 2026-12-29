import Lean

/-! Finite rational budget checks for the exact all-label parity transport.
The circular section argument, transport theorem and sine-kernel integral are
analytic and are not formalized here. -/
namespace Bgs.NativeFinite32ParityTransportFinite

theorem pairMismatchBound (w : Rat) : 2*(2*w) = 4*w := by grind

theorem first31Harmonic : (7:Rat)/11 - 78/1000000 > 6362/10000 := by native_decide

theorem level32Harmonic : (7:Rat)/11 - 86/1000 > 55/100 := by native_decide

theorem first31Parity : (1:Rat) - 1/41 - 156/1000000 > 975/1000 := by native_decide

theorem level32Parity : (1:Rat) - 1/41 - 172/1000 > 803/1000 := by native_decide

theorem sineUpper : ((22:Rat)/7)^2/144 < 69/1000 := by native_decide

end Bgs.NativeFinite32ParityTransportFinite
