import Mathlib.Tactic.NormNum

/-! Exact scalar checks for the r=205 grouped-return certificate.
These inequalities take the replayed commutator and generator bounds as
inputs; no unitary, Duhamel, or probabilistic argument is formalized. -/
namespace Bgs.EvenPellGroupedCertificateArithmetic

theorem generator_bound :
    (5413230000 : ℚ) / 4000^2 < (184 / 10)^2 := by norm_num

theorem grouped_return_bound :
    (2945 : ℚ) / 100000 * (184 / 10) +
      ((2945 : ℚ) / 100000)^2 * 49 / 2 < 564 / 1000 := by norm_num

theorem void_bound :
    (1 - ((564 : ℚ) / 1000)^2 / 2) * (999 / 1000) / 2 > 42 / 100 := by
  norm_num

/-- Rational enclosure for the largest-eigenvalue test of Haar CUE. -/
def cueComplement : ℚ :=
    ((22 : ℚ) / 7)^2 / 36 - ((157 : ℚ) / 50)^4 / 1800 +
      ((22 : ℚ) / 7)^6 / 141120

theorem cue_bound :
    0 < cueComplement ∧ cueComplement < 1 ∧
      cueComplement / (1 + cueComplement + cueComplement^2 / 2) < 182 / 1000 := by
  norm_num [cueComplement]

end Bgs.EvenPellGroupedCertificateArithmetic

#print axioms Bgs.EvenPellGroupedCertificateArithmetic.generator_bound
#print axioms Bgs.EvenPellGroupedCertificateArithmetic.grouped_return_bound
#print axioms Bgs.EvenPellGroupedCertificateArithmetic.void_bound

#print axioms Bgs.EvenPellGroupedCertificateArithmetic.cue_bound
