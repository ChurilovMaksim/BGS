import Std

theorem constrainedGreenExampleReducedDet :
    (1 : Int) * 1024^2 = 16*65536 ∧ 1023^2 = 1046529 := by decide

theorem constrainedGreenUnequalShortWeights :
    ((2-1 : Int)^2=1) ∧ ((2-2 : Int)^2=0) := by decide

theorem constrainedGreenExampleTotalLength :
    (3+4+1+2 : Nat)=10 ∧ 2^10=1024 := by decide
