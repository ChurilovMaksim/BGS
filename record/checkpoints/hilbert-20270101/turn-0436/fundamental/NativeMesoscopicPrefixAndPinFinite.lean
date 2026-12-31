import Lean

/-! Finite parts of the prefix heat regularization, hook and hot-pin proofs.
No claim that these identities formalize stochastic calculus or the native trace input. -/
namespace Bgs.NativeMesoscopicPrefixAndPinFinite

theorem midpointCost (x j : Rat) :
  ((j-x)^3-(j-1-x)^3)/3=(x-(j-1/2))^2+1/12 := by grind

theorem squaredOrderedCDF (x j : Rat) :
  (j-x)^2-(j-1-x)^2=(2*j-1)-2*x := by grind

theorem hookCasimir (N k l : Rat) :
  (((N-1)/2-l+k)^2-((N-1)/2-l)^2)=N*k+k*(k-1-2*l) := by grind

theorem symmetricWeights (k l : Int) : (2*(k-1-l)-k+1)=-(2*l-k+1) := by grind

theorem combSplit (k j : Int) : (k-j)+j=k := by omega

theorem secondCostOptimal (s u : Rat) : (s/2)^2-u*(s-u)=(u-s/2)^2 := by grind

theorem neumannCubeForCount (n : Nat) : n^3 ≤ n+2*n*(n-1)*(2*n-1) := by
  cases n with
  | zero => decide
  | succ k =>
    have he : (k+1)-1=k := by omega
    have he2 : 2*(k+1)-1=2*k+1 := by omega
    rw [he,he2]
    have he3 : (k+1)+2*(k+1)*k*(2*k+1) = (k+1)^3+3*k^3+3*k^2 := by grind
    rw [he3]
    omega

theorem hsChordMix (z c : Rat) : 2*(1-c)+c*(2-2*z)=2-2*c*z := by grind

theorem commonOriginKernelSum (a b : Rat) : (a+b)^2 ≤ 2*(a^2+b^2) := by
  by_cases h : a≤b
  · have hn : 0≤b-a := by grind
    have hs := Rat.mul_nonneg hn hn
    grind
  · have hn : 0≤a-b := by grind
    have hs := Rat.mul_nonneg hn hn
    grind

#print axioms midpointCost
#print axioms squaredOrderedCDF
#print axioms hookCasimir
#print axioms symmetricWeights
#print axioms combSplit
#print axioms secondCostOptimal
#print axioms neumannCubeForCount
#print axioms hsChordMix
#print axioms commonOriginKernelSum
end Bgs.NativeMesoscopicPrefixAndPinFinite
