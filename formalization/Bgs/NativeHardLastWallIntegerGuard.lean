import Std

/-! Finite bounds for the integer-radius hard wall; plaque analyticity is not formalized. -/

theorem literalOtherModesCleared :
    (165792 : Nat) * 1000 < 174 * 960400 ∧
    165792 * 60025 = 10362 * 960400 := by decide

theorem dominantDerivativeMarginCleared :
    (2 : Nat) * 707^2 < 1000^2 ∧
    9 * 707 - 174 * 10 > 460 * 10 := by decide

theorem hardWallPowerSeparationCleared :
    (4 : Int)*200 - 13*49 = 163 ∧
    3*200 - 9*49 = 159 ∧
    200 - 4 = 196 ∧ 163 < 196 ∧ 159 < 196 := by decide

theorem hardUpperPrefactorCleared :
    (2 : Nat) * 4 = 2^3 := by decide
