import Std
/-! Finite signed-count and arithmetic gates, not formal proofs of measure convergence. -/
namespace QuantizedWinding
theorem trueCorridor : (5:Rat)/41+36/41=1 := by decide +kernel
theorem n33TV : (36:Rat)/41-355/1000>523/1000 := by decide +kernel
theorem n32TV : (36:Rat)/41-41/50000>877/1000 := by decide +kernel
theorem windingPartition (total regular singular:Nat) (h:total=regular+singular) : total-regular=singular := by omega
theorem noRepeatedDefect (n:Nat): n-n=0 := by omega
theorem simplePoleDefect (n:Nat) (h:0<n): 1+(n-1)=n := by omega
theorem telescopePrimitive (s p0 p1:Int): s+p1-p0-s=p1-p0 := by omega
theorem positiveSizeBias : (2:Rat)*(1/8)+3*(1/4)=1 := by decide +kernel
theorem secondShapeIntegral : ((1/2:Rat)-(1/3))/(3-2)=1/(2*3) := by decide +kernel
theorem tripleShapeIntegral : (1/2:Rat)/((2-3)*(2-4))+(1/3:Rat)/((3-2)*(3-4))+(1/4:Rat)/((4-2)*(4-3))=1/(2*3*4) := by decide +kernel
#print axioms trueCorridor
#print axioms n33TV
#print axioms n32TV
#print axioms windingPartition
#print axioms noRepeatedDefect
#print axioms simplePoleDefect
#print axioms telescopePrimitive
#print axioms positiveSizeBias
#print axioms secondShapeIntegral
#print axioms tripleShapeIntegral
end QuantizedWinding
