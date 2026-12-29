import Lean

namespace NativeLosslessSynchronizedCorrectedPairStationaryMassFinite

theorem scalarCalibrationRaw (u v lam : Int) (h : v=u*lam) :
    v-u=u*(lam-1) := by
  rw [h,Int.mul_sub,Int.mul_one]

theorem diagonalSelectorTwoDates (a b c d : Nat) :
    (a=c ∧ b=d) ↔ ((a,b)=(c,d)) := by simp

theorem canonicalIntegralCleared : (3 : Nat)*8 = 4*2*3 := by decide

theorem fixedResolventExponentMargin : (3 : Nat)*10 < 4*10 := by decide

end NativeLosslessSynchronizedCorrectedPairStationaryMassFinite
