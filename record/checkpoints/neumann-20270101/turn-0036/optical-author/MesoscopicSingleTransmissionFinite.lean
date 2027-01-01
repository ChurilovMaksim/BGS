import Std
/-! Exact bounded rational checks for the optical readout and analytic scaling constants. -/
namespace MesoscopicSingleTransmission
def P (s : Rat) := (s-1)^2/((1+s)*(1+2*s))
def lap (s : Rat) := 1/2 - 4/(1+s)+(9/2)/(1+2*s)
theorem twoLap0 : lap 0 = P 0 := by decide +kernel
theorem twoLap1 : lap 1 = P 1 := by decide +kernel
theorem twoLapRat : lap (7/13) = P (7/13) := by decide +kernel
theorem sharpDark : P 0 = 1 := by decide +kernel
theorem sharpUnit : P 1 = 0 := by decide +kernel
theorem varianceUpper : (1+(1/2:Rat))^2*(1-(1/2:Rat)^2) = 27/16 := by decide +kernel
theorem closure : (1:Rat)-(1-2*(1/3:Rat)+(1/3:Rat)^2)*(1-(1/3:Rat)^2) =
  2*(1-(1/3:Rat)^2)*(1/3:Rat)+(1/3:Rat)^4 := by decide +kernel
theorem deficitDenominator : (1+4:Rat)*(1+2*4)=45 := by decide +kernel
theorem positiveGoodRadius (d : Nat) (h : 8*d ≤ 1) : d=0 := by omega
theorem boundedCoefficientScale : 4*(1/8:Rat)=1/2 := by decide +kernel
theorem widenedPowerWitness : (1/10:Rat)<(1/2:Rat)/4 ∧ (1/2:Rat)/8 < (1/10:Rat) := by decide +kernel
theorem preservedNativeLayer : 8*(5+205+8405)+1=41^3 := by decide +kernel
theorem quarterNotEighth : (4:Rat)*(1/10)<1/2 ∧ ¬((8:Rat)*(1/10)<1/2) := by decide +kernel
#print axioms twoLap0
#print axioms twoLap1
#print axioms twoLapRat
#print axioms sharpDark
#print axioms sharpUnit
#print axioms varianceUpper
#print axioms closure
#print axioms deficitDenominator
#print axioms positiveGoodRadius
#print axioms boundedCoefficientScale
#print axioms widenedPowerWitness
#print axioms preservedNativeLayer
#print axioms quarterNotEighth
end MesoscopicSingleTransmission
