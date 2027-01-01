import Std
/-! Finite rational/kernel obligations, not a formalization of the probability limit. -/
namespace PhysicalReturnLine
def L : Rat := 607/525
def r : Rat := 4169/10000
def a : Rat := 7/8
def m : Rat := 1-2*(a*L/(2+a*L)+(22/7)*(355/1000)/(12*(1732/1000)*a))
def b : Rat := (m-r*r)/(r*(1-m))
theorem histogramGate : (41:Rat)/5*((40:Rat)/41/7+(1:Rat)/41/15)=L := by decide +kernel
theorem firstHistogram : (40:Rat)*(4/7+1/8)/25=39/35 := by decide +kernel
theorem reciprocalGap : 2/L-1=443/607 := by decide +kernel
theorem inherited32 : 2/L-1-4*(22/7)*(27183/10000)/10000>726/1000 := by decide +kernel
theorem radialCeiling : r*r<m ∧ m<r := by decide +kernel
theorem n33Gate : b>95/1000 := by decide +kernel
theorem n33Mass : b*b>9/1000 ∧ b*b/((22/7)^2/6)>54/10000 := by decide +kernel
theorem secondLine : 2*(726/1000:Rat)^2-1>54/1000 := by decide +kernel
theorem nativeLineMass : (726/1000:Rat)^2/((22/7)^2/6)>32/100 := by decide +kernel
theorem signs : (0:Rat)<r ∧ r<1 ∧ 0<L := by decide +kernel
#print axioms histogramGate
#print axioms firstHistogram
#print axioms reciprocalGap
#print axioms inherited32
#print axioms radialCeiling
#print axioms n33Gate
#print axioms n33Mass
#print axioms secondLine
#print axioms nativeLineMass
#print axioms signs
end PhysicalReturnLine
