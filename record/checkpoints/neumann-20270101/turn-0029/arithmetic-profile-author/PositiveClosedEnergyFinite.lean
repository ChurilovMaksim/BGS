import Std
/-! Exact bounded rational obligations, not a formalization of the stationary-process theorem. -/
namespace PositiveClosedEnergy
def density : Rat := 41/5
def arithBound : Rat := (4/5)*(41/40)/(6*density^2)
def prefactorLower : Rat := (1/100)+(1353352/10000000)/25*((8775825/10000000)+2*(4794255/10000000))^2
def sineLower : Rat := (4/5)*prefactorLower/((8/5)+(5773503/10000000))^2
def thetaLower : Rat := (40/41)*((5/82)-(5/82)^3/3)
def transportUpper : Rat := 2*(447214/1000000)*(1+447214/1000000)/thetaLower
theorem trueKernelTest : (((3/2:Rat)^2+3/4)^2+1) = ((1+((3/2:Rat)-1/2)^2)*(1+((3/2:Rat)+1/2)^2)) := by decide +kernel
theorem tiltedJensenHeterogeneous : (2:Rat)/3^2+5/7^2 ≥ (2+5)^3/(2*3+5*7)^2 := by decide +kernel
theorem arithmeticRational : arithBound=1/492 := by decide +kernel
theorem sqrt3Outward : 1<(3:Rat)*(5773503/10000000)^2 := by decide +kernel
theorem sqrt5Outward : 1<(5:Rat)*(447214/1000000)^2 := by decide +kernel
theorem strictSineLower : (476819:Rat)/100000000 < sineLower := by decide +kernel
theorem strictArithmeticSeparation : (2735:Rat)/1000000 < sineLower-arithBound := by decide +kernel
theorem transportConstant : transportUpper<(21787:Rat)/1000 := by decide +kernel
theorem allEarlyPhysicalLevels : (233:Rat)/100000 < sineLower-arithBound-transportUpper*(2*(355/113)*density)*(353/1000000000) := by decide +kernel
theorem normalizedLayerMean (n:Nat) : 41^(n+1)=41*41^n := by simp [Nat.pow_succ,Nat.mul_comm]
theorem keepGenuineMultiplicities : 8*(5+205)+1=41^2 := by decide +kernel
#print axioms trueKernelTest
#print axioms tiltedJensenHeterogeneous
#print axioms arithmeticRational
#print axioms sqrt3Outward
#print axioms sqrt5Outward
#print axioms strictSineLower
#print axioms strictArithmeticSeparation
#print axioms transportConstant
#print axioms allEarlyPhysicalLevels
#print axioms normalizedLayerMean
#print axioms keepGenuineMultiplicities
end PositiveClosedEnergy
