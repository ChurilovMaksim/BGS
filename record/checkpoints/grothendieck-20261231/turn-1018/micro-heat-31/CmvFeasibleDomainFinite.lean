import Lean

/-! Finite algebraic checks for the fixed-support half-depth CMV density and
Gram trace-distance estimate. The change-of-variables, logarithm, OPUC analysis,
Gaussian probability and coherent clock limit remain mathematical proofs in the text. -/
namespace Bgs.CmvFeasibleDomainFinite

theorem halfDepthExponent (K j : Nat) (hj : j < K) :
    2*(K-1-j) = (2*K+1)-3-2*j := by omega

theorem entropyDifference (K j : Nat) (hj : j < K) :
    (2*K+1)-j-2 = 2*(K-1-j)+(j+1) := by omega

def fact : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*fact n

def rising (n : Nat) : Nat → Nat
  | 0 => 1
  | j+1 => rising n j * (n+j)

theorem risingFactorial (n j : Nat) : fact n * rising (n+1) j = fact (n+j) := by
  induction j with
  | zero => simp [rising]
  | succ j ih =>
    simp only [rising]
    rw [← Nat.mul_assoc, ih]
    have he : n+1+j = n+j+1 := by omega
    rw [he]
    change fact (n+j)*(n+j+1) = (n+j+1)*fact (n+j)
    exact Nat.mul_comm _ _

theorem halfDepthNormalization (K : Nat) :
    fact K * rising (K+1) K = fact (2*K) := by
  rw [risingFactorial]
  congr 1
  omega

/-- Numerator of derivative of x-1-log x-(x-1)^2/(2(x+1)). -/
theorem scalarDerivativeNumerator (x : Rat) :
    2*(x+1)*(x+1)-x*(x+3) = x*x+x+2 := by grind

theorem scalarDerivativePositiveFactor (x : Rat) (hx : 0 < x) :
    0 < x*x+x+2 := by
  have h := Rat.mul_nonneg (show 0 ≤ x by grind) (show 0 ≤ x by grind)
  grind

/-- Two-endpoint row Jacobian factors: each complex coordinate pairs two real directions. -/
theorem pairedRealPowers (a : Rat) : (a*a)*(a*a) = a*a*a*a := by
  grind

#print axioms halfDepthExponent
#print axioms entropyDifference
#print axioms halfDepthNormalization
#print axioms scalarDerivativeNumerator
#print axioms scalarDerivativePositiveFactor
#print axioms pairedRealPowers
end Bgs.CmvFeasibleDomainFinite
