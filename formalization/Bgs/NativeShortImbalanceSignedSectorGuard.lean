import Lean

namespace BGS.NativeShortImbalanceSignedSectorGuard

theorem fixedSectorExceedsCUECorrection :
    (4 : Nat)*100000000000 < 3*157292958837 := by decide

theorem conditionalExteriorPositive :
    (4 : Nat)*100000000000 + 23959625500*3 < 3*157292958837 := by decide

theorem jointExteriorThreshold :
    (45861057 : Nat)*25000 + 157292958837 = 903819383837 + 400000000000 := by decide

end BGS.NativeShortImbalanceSignedSectorGuard
