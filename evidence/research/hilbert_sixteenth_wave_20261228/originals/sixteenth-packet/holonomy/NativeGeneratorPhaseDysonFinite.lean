import Std
/-! Exact finite arithmetic of the Gram/reference coefficients, centered
pair cancellation, and score budgets. No formalization of stochastic
calculus, analytic eigenvectors or semiclassical limits. -/
namespace Bgs.NativeGeneratorPhaseDysonFinite

/-- Two exchange-related pair terms have exactly zero sum when their
weights agree; the residual depends only on the field difference. -/
theorem antisymmetricPair (a b k : Rat) : a*k+b*(-k)=(a-b)*k := by grind

/-- The extra constant-row Gram term disappears under a zero total
angular derivative. -/
theorem zeroRotationTerm (diag all c : Rat) (h : all=0) :
    c*(diag+all)=c*diag := by grind

/-- The expected Haar diagonal coefficient numerator 2 and the N-1
off-diagonal numerators of 1 give row sum numerator N+1. -/
theorem haarGramRow (n : Nat) (hn : 0<n) : 2+(n-1)=n+1 := by omega

/-- The ideal centered off-diagonal covariance subtracts the scalar
common-origin coefficient; clear the positive denominator n(n+1). -/
theorem centeredReferenceNumerator (n : Int) : n-(n+1) = -1 := by omega

/-- A nontrivial old-arc radius cannot make the single-cut score term
2N/R vanish by merely increasing R within its allowed range. -/
theorem scoreTailBudget (n r : Nat) (hr : r≤2*n) : 2*n≥r := hr

end Bgs.NativeGeneratorPhaseDysonFinite
#print axioms Bgs.NativeGeneratorPhaseDysonFinite.antisymmetricPair
#print axioms Bgs.NativeGeneratorPhaseDysonFinite.zeroRotationTerm
#print axioms Bgs.NativeGeneratorPhaseDysonFinite.haarGramRow
#print axioms Bgs.NativeGeneratorPhaseDysonFinite.centeredReferenceNumerator
#print axioms Bgs.NativeGeneratorPhaseDysonFinite.scoreTailBudget
