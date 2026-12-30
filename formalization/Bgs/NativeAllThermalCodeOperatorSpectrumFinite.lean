import Std
/- Finite arithmetic controls for the entangled shell and thermal-spectrum
   proofs. No analytic Mehler/Duhamel estimate is claimed formalized. -/
namespace BGS.NativeAllThermalCodeOperatorSpectrumFinite
theorem shellDimension (k j : Nat) : k*(j+1)=k*j+k := by grind
theorem halfWeightBothSides (q j : Nat) :
    (q^j)*(q^j)=q^(j+j) := by rw [Nat.pow_add]
theorem heatDenominator (s : Int) :
    (1-s^2)*(1+s^2)=1-s^4 := by grind
theorem optimizedParameterBudget (j : Int) :
    (j+1)-j=1 := by grind
theorem oscillatorDiagonal (u v : Int) :
    (u+v)^2+(u-v)^2=2*(u*u+v*v) := by grind
theorem cylinderCosineBudget (b x : Int) :
    (b*x)*(b*x)=b^2*x^2 := by grind
theorem coefficientBudgetNumerators : 4*82=328 ∧ 4*10000=40000 := by decide
theorem theta199ToQ99 :
    (100:Nat)*(199-1)=99*(199+1) := by decide
theorem rootThermalDenominator :
    (198^2*100^4 : Nat)<(100^4-99^4)*1000^2 := by decide
theorem finiteCutoff100 :
    (2719*100 : Nat) < (17^2)*1000 := by decide
theorem cutoffBudget39 :
    (167*17+2*101*259/1000 : Nat) < 4000 := by decide
theorem wholeWeightedThermalBudget :
    (844+2072 : Nat)<3000 := by decide
end BGS.NativeAllThermalCodeOperatorSpectrumFinite
