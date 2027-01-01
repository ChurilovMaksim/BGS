import Std
/-! Finite algebraic kernels for the matrix-mark tail; the analytic marked resolvent is not formalized. -/
namespace BinaryApertureTailFinite
/-- Reversed off-diagonal entries share the same sign monomial; the exact variance surplus. -/
theorem pairedEntryVariance (a b : Int) : 2*(a^2+b^2)-(a+b)^2=(a-b)^2 := by grind
/-- Centering subtracts the identical scalar old field on a diagonal entry only. -/
theorem centeredTailDecomposition (a b c d : Rat) : (a+b)-(c+d)=(a-c)+(b-d) := by grind
/-- The nonreplacement probability denominator in the pair-difference Fourier average is N-1;
its ratio is at most 2 for N≥2. -/
theorem withoutReplacementRatio (n : Nat) (hn : 2≤n) : n≤2*(n-1) := by omega
/-- Rank-count propagation is additive even for repeated eigenvalues. -/
theorem rankCountPropagation (n j : Nat) : n-j-1=n-(j+1) := by omega
/-- Total sign products are unchanged by reversing the two row/column endpoints. -/
theorem unorderedSignPair (s t : Int) : s*t=t*s := by grind
/-- Uniform fixed-r variance from two nonnegative components: 2+2≤4. -/
theorem tailVarianceSum (a b : Nat) : 2*a+2*b≤4*(a+b) := by omega
end BinaryApertureTailFinite
