import Lean

/-! Rational quantitative kernels for the positive canonical pin theorem.
Not a formalization of Parseval, point-process compactness, or H². -/
namespace Bgs.PositiveCanonicalPinKernel

theorem phaseOscillation (M C d E : Rat)
    (hM : 0 ≤ M) (hC : 0 ≤ C)
    (hArc : M^2 ≤ 2*C^2*d) (hExcess : d*M^2 ≤ 4*E) :
    M^4 ≤ 8*C^2*E := by
  have ha := Rat.mul_le_mul_of_nonneg_left hArc (Rat.pow_nonneg (n:=2) hM)
  have hc := Rat.pow_nonneg (n:=2) hC
  have hb := Rat.mul_le_mul_of_nonneg_left hExcess (show 0 ≤ 2*C^2 by grind)
  grind

/-- Finite-K engineering safeguard: use the positive residual; do not throw
away the exterior term or interpret the return index as a Fourier cutoff. -/
theorem positiveTailCeiling (v s u err : Rat)
    (hApprox : 0 ≤ v-s ∧ v-s ≤ err) (hCut : s ≤ u) :
    s ≤ v ∧ v ≤ u+err := by
  grind

theorem circularRootModulus (p d : Rat) (hd : 0 ≤ d) (hp : 0 ≤ p) :
    72*p^2*d*(1-d) ≤ 72*p^2*d := by
  have hd2 := Rat.pow_nonneg (n:=2) hd
  have hp2 := Rat.pow_nonneg (n:=2) hp
  have := Rat.mul_nonneg hp2 hd2
  grind

#print axioms phaseOscillation
#print axioms positiveTailCeiling
#print axioms circularRootModulus
end Bgs.PositiveCanonicalPinKernel
