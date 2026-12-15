import Std

/-! Finite algebraic guards; no hard orbit membership or Fourier estimate is formalized. -/

theorem halfOpenLastDateUnique (first next later level : Int)
    (horder : next ≤ later) (hFirstLast : first ≤ level ∧ level < next) :
    ¬ later ≤ level := by omega

theorem equalityStaysOnNextDate (next level : Int) (h : next = level) :
    ¬ level < next := by omega

theorem stableHexagonAreaCleared :
    (2 : Nat)*4 - 2*1 = 2*3 := by decide

theorem hardAbsoluteCoefficientCleared :
    (9 : Nat)*46117*2800000 = 138351*2*4200000 := by decide

theorem gammaIntervalAndOptimizationCleared :
    (6 : Nat)*17 < 8*13 ∧ 2*8 < 17 ∧
    2*8 = 4*17 - 13*4 ∧
    3*17 - 4*8 = 19 ∧
    3*17 - 9*4 = 15 := by decide
