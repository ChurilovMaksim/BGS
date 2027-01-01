import Std
/-! Exact finite arithmetic checks only. The spectral projection and limit
arguments are not claimed to be formalized. -/
namespace ContinuumReturnAtom
def eta : Rat := 2/(10^10)
theorem rationalMesh : 2+2*13*1002/eta < 131*(10:Rat)^12 := by decide +kernel
theorem rationalMeshFailure : 131*(10:Rat)^12*32*(1/10^36)/eta^2<1/4 := by decide +kernel
theorem rationalCayley : 4*eta*2100^2/(1/2)<1/64 := by decide +kernel
theorem fullCover : (1:Rat)-1/4-1/8>1/8 := by decide +kernel
theorem smoothingTolerance : (1:Rat)/64+1/32<1/16 := by decide +kernel
theorem gammaTail : 2*(1:Rat)/16=1/8 := by decide +kernel
theorem harmonicPenalty (k:Nat) (h:2≤k) : 2*k≤k*k := Nat.mul_le_mul_right k h
theorem distinctClocksCollapse (d k j:Nat): k+j*d≠(k+1)+j*d := by omega
theorem rankOneDominance (a mass q:Int) (ha:a+q≤1) (hm:2*mass≤2*a+q) :
  a≥2*mass-1 := by omega
theorem monomialWeights : (1:Rat)+1/2^2+1/3^2=49/36 := by decide +kernel
#print axioms rationalMesh
#print axioms rationalMeshFailure
#print axioms rationalCayley
#print axioms fullCover
#print axioms smoothingTolerance
#print axioms gammaTail
#print axioms harmonicPenalty
#print axioms distinctClocksCollapse
#print axioms rankOneDominance
#print axioms monomialWeights
end ContinuumReturnAtom
