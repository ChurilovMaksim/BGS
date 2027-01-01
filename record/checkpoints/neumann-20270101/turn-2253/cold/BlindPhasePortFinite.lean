import Std
/-! Bounded formal kernels: constant/linear through quartic leading-coefficient
readouts away from the zero node; unchanged 41-adic count and physical local
interval contrasts. These do not formalize probability, the analytic Jacobi
identity, spectral limits, or the native-matrix input transport. -/
namespace BlindPhasePort
def q2 (a b c x : Int) := a*x*x + b*x + c
def q3 (a b c d x : Int) := a*x*x*x + b*x*x + c*x + d
def q4 (a b c d e x : Int) := a*x*x*x*x + b*x*x*x + c*x*x + d*x + e
theorem recoverQuadratic (a b c : Int) :
  q2 a b c 3 - 2*q2 a b c 2 + q2 a b c 1 = 2*a := by
  simp only [q2]; omega
theorem recoverCubic (a b c d : Int) :
  q3 a b c d 4 - 3*q3 a b c d 3 + 3*q3 a b c d 2 - q3 a b c d 1 = 6*a := by
  simp only [q3]; omega
theorem recoverQuartic (a b c d e : Int) :
  q4 a b c d e 5 - 4*q4 a b c d e 4 + 6*q4 a b c d e 3 -
  4*q4 a b c d e 2 + q4 a b c d e 1 = 24*a := by
  simp only [q4]; omega
theorem missingNodeAmbiguity :
  q2 1 (-3) 2 1 = 0 ∧ q2 1 (-3) 2 2 = 0 ∧ q2 1 (-3) 2 3 ≠ 0 := by decide +kernel
theorem gaugeScaleShift : ((12-2:Rat)/5)=2 ∧ ((27-2:Rat)/5)=5 := by decide +kernel
theorem interiorProbability :
  (((1:Rat)/2-6/41)/(1/2+6/41))=(29:Rat)/53 := by decide +kernel
theorem physicalWindowLength : (41:Rat)/5/4=41/20 := by decide +kernel
theorem physicalCentralContrast :
  (29:Rat)/212-4*(41/5)/10000>1335/10000 := by decide +kernel
-- π>3.14 supplies 1/π < 1/(314/100) in the separate proof.
theorem offIdentityContrast :
  (29:Rat)/212 - 4*(41/5)/10000 - (3/16)/(314/100)>73/1000 := by decide +kernel
theorem equalPriorGain : (1+(73:Rat)/1000)/2=1073/2000 := by decide +kernel
theorem varianceCertificate :
  ((73:Rat)/1000)^2/4=5329/4000000 := by decide +kernel
#print axioms recoverQuadratic
#print axioms recoverCubic
#print axioms recoverQuartic
#print axioms missingNodeAmbiguity
#print axioms gaugeScaleShift
#print axioms interiorProbability
#print axioms physicalWindowLength
#print axioms physicalCentralContrast
#print axioms offIdentityContrast
#print axioms equalPriorGain
#print axioms varianceCertificate
end BlindPhasePort
