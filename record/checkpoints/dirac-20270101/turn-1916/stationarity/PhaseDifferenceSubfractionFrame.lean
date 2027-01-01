import Std
/-! Finite algebraic kernels for the two phase-difference/readout theorems. No assertion here
that an infinite-volume limit, an analytic determinant identity, or a full design has been formalized. -/
namespace PhaseDifferenceSubfractionFrame
/-- The projective quotient has a nonzero constant pivot for two distinct phase settings. -/
theorem phasePivot (η ζ : Rat) (h : η ≠ ζ) : η-1+(1-ζ)*1 ≠ 0 := by grind
/-- Recover the unknown old resolvent from the two rank-one gate outputs, without using old traces. -/
theorem undoTwoGates (η ζ G Q : Rat)
    (h : Q*(ζ+(1-ζ)*G)=η+(1-η)*G) : G*(η-1+(1-ζ)*Q)=η-ζ*Q := by grind
/-- In particular, if the gate outputs coincide at the disk point then the old normalized return is one. -/
theorem coincidentReadout (η ζ G : Rat) (h : η ≠ ζ)
    (hq : ζ+(1-ζ)*G=η+(1-η)*G) : G=1 := by
  have hz : (η-ζ)*(G-1)=0 := by grind
  grind
/-- Signed two-setting polarization: separate squares vanish from all mixed modes. -/
theorem differenceSquare (u v ubar vbar : Rat) :
  (u-v)*(ubar-vbar)=u*ubar+v*vbar-u*vbar-v*ubar := by grind
/-- At each boundary arc the squared difference is the XOR indicator; no counting moment needed. -/
theorem binaryIncrement (u v : Bool) :
  (if u != v then (1:Int) else 0) = ((if u then (1:Int) else 0)-(if v then (1:Int) else 0))^2 := by
  cases u <;> cases v <;> decide
/-- Positive two-coordinate mark vectors preserve the exact real slope of every atomic label. -/
theorem recoverSlope (x g s : Rat) (hg : g≠0) (hs : s≠0) : (s*x*g)/(s*g)=x := by grind
/-- Multiple atoms at the same slope add with the original multiplicity. -/
theorem recoverMultiplicities (j k g : Rat) (hg : g≠0) : (j*g+k*g)/g=j+k := by grind
/-- Shared-row and different-row Haar column correlations obey the exact row-completion law.
The variance/covariance identities are denominator-cleared, so the lemma is purely algebraic. -/
theorem conditionalSameRow (n : Rat) : 2*n+(n-1)*n=n*(n+1) := by grind
theorem conditionalOtherRow (n : Rat) : n*(n-1)+(n-1)*n^2=n*(n^2-1) := by grind
/-- A rank-one test cannot distinguish coincident spectra if the same phase is used twice. -/
theorem equalPhaseBlackout (η b : Rat) : (1-η*b)-(1-η*b)=0 := by grind
end PhaseDifferenceSubfractionFrame
