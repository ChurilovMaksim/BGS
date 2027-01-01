import Std
/-! Finite coefficient, telescoping, threshold and component kernels. No continuous limit is formalized here. -/
namespace ZeroClockAllOrders
def choose : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => choose n k + choose n (k+1)
def b (N l k:Nat):Rat := if l<k then 0 else (choose l k:Rat)/choose (l+N-1) k
def row (N m k:Nat):Rat := (k:Rat)/m*(b N m k-b N (m-N) k)
theorem singleWeight : row 5 1 1=1/5 := by decide +kernel
theorem onlyRow : row 5 3 3=1/35 := by decide +kernel
theorem firstPastFull : row 3 4 1=1/12 := by decide +kernel
theorem forcedBelow : row 4 2 3=0 := by decide +kernel
theorem internalCoeff : row 4 4 2=1/7 := by decide +kernel
theorem kernelDifference : b 7 11 3-b 7 10 3=b 7 11 3*(3*6)/(11*(11+7-1-3):Rat) := by decide +kernel
theorem coefficientEdge : (4:Rat)/2*(b 4 4 2-b 4 3 2)=6/35 := by decide +kernel
theorem positivePhysicalGap : (864:Rat)/1000-(355/1000+10/41)>265/1000 := by decide +kernel
theorem earlyPhysicalGap : (864:Rat)/1000-(41/5/10000+10/41)>619/1000 := by decide +kernel
theorem unitTag : (((1:Rat)-1)^2+(0:Rat)^2)/((1+1)^2+0^2)=0 := by decide +kernel
theorem vacuumTag : (((0:Rat)-1)^2+(9:Rat)^2)/((0+1)^2+9^2)=1 := by decide +kernel
theorem nonuniformTag : (((1/2:Rat)-1)^2)/((1/2+1)^2)=1/9 := by decide +kernel
#print axioms singleWeight
#print axioms onlyRow
#print axioms firstPastFull
#print axioms forcedBelow
#print axioms internalCoeff
#print axioms kernelDifference
#print axioms coefficientEdge
#print axioms positivePhysicalGap
#print axioms earlyPhysicalGap
#print axioms unitTag
#print axioms vacuumTag
#print axioms nonuniformTag
end ZeroClockAllOrders
