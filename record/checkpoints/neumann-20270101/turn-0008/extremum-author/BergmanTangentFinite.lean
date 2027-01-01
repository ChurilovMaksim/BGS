import Std
/-! Exact finite constituent guards. No formalization of the full probabilistic limit is claimed. -/
namespace BergmanTangent
theorem exponentBalance : (1:Rat)-4/7-1/7=2/7 := by decide +kernel
theorem varianceAtI : (4:Rat)/2=2 := by decide +kernel
theorem kernelDiagonal : (1:Rat)/(2^2)=1/4 := by decide +kernel
theorem halfRadialCensus : (1:Rat)/2*(1/2)=1/4 := by decide +kernel
theorem markWindow : (1:Rat)-1/4=3/4 := by decide +kernel
theorem cropCert (m u:Nat) (h:2*u<m): u<m := by omega
theorem badBinDistance (m u:Nat) (h:2*u≤m) : m≤2*(m-u) := by omega
theorem integerCost (y h:Nat) (hy:0<y) (h' : y≤ h): 0<h := by omega
theorem rayCensus : (5:Rat)/41 +36/41=1 := by decide +kernel
theorem arithmeticLayer : (8:Rat)/(41/5)*(41/40)=1 := by decide +kernel
#print axioms exponentBalance
#print axioms varianceAtI
#print axioms kernelDiagonal
#print axioms halfRadialCensus
#print axioms markWindow
#print axioms cropCert
#print axioms badBinDistance
#print axioms integerCost
#print axioms rayCensus
#print axioms arithmeticLayer
end BergmanTangent
