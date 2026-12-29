import Lean
set_option exponentiation.threshold 500

/-! Exact finite prime-certificate residues, normalization and interval-kernel
algebra; no primality oracle and no formal claim about physical asymptotics. -/
namespace Bgs.NativePrimeCanonicalDichotomyFinite
def qMinus : Nat := 10025078*3^83+1
def pMinus : Nat := 2*qMinus-1
def pPlus : Nat := 7559*2^143+1
theorem primeWitnessMinus : pMinus=80016932374245658812190653187706987442750845413 := by decide
theorem primeWitnessPlus : pPlus=84285666477846490163434247211474482311852982273 := by decide
theorem inertResidue : pMinus%8=5 := by decide
theorem splitResidue : pPlus%8=1 := by decide
theorem minusCertificateSquare : 3^166>pMinus ∧ 3^166>qMinus := by decide
theorem plusCertificateSquare : 2^286>pPlus := by decide
theorem splitOrderFloor : 2^142*10^160≥10*pPlus^4 := by decide
theorem signArcLoad (a b:Rat) (ha:0≤a) (hb:0≤b) :
    (a-b)*(a-b) ≤ a*a+b*b := by
  have ab := Rat.mul_nonneg ha hb
  grind
theorem chordReturnIdentity (r:Rat) : 1-(2-2*r)/2 = r := by grind
theorem oddClockWeights : 32*(1000-21)^2*(2*(4*10000)^2-(7*122)^2)^2*10 > 34*(3000)^2*(2*(4*10000)^2)^2 := by decide
theorem amplitudeFloor : (9*400+240*122)^2*10<7*(40000)^2 := by decide
#print axioms primeWitnessMinus
#print axioms primeWitnessPlus
#print axioms inertResidue
#print axioms splitResidue
#print axioms minusCertificateSquare
#print axioms plusCertificateSquare
#print axioms splitOrderFloor
#print axioms signArcLoad
#print axioms chordReturnIdentity
#print axioms oddClockWeights
#print axioms amplitudeFloor
end Bgs.NativePrimeCanonicalDichotomyFinite
