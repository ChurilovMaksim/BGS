import Std

/-! Exact finite arithmetic of the fixed-radius sign certificate. -/

def hardFact : Nat → Nat
  | 0 => 1
  | n+1 => (n+1) * hardFact n

theorem cosineLowerMarginCleared :
    (720 : Nat) - 360 + 30 - 1 = 389 ∧ 2 * 389 > 720 := by decide

theorem exactGeometricTailCleared :
    (4 : Nat)*25^100*(103*104)*10^22 <
      3*hardFact 102*(103*104-625) := by decide

theorem gridAndTailMarginCleared :
    -(284465 : Int)*10^14 + 5*10^18 + 3 < -23*10^18 := by decide

theorem derivativeHaloCleared :
    (3 : Nat)*2000 = 5*1200 := by decide

theorem optimizedPrefactorCleared :
    (12 : Nat)*5950000 = 17*4200000 := by decide
