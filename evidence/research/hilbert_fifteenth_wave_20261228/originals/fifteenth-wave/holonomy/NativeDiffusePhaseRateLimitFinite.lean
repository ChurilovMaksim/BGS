import Std
/-! Exact exponent arithmetic and finite covariance coefficients; not a
formalization of diffusion or the spectral theorem. -/
namespace Bgs.NativeDiffusePhaseRateLimitFinite

/-- Adding the two strict exponent inequalities from the single-cut
proof forces the fourth-power exponent to remain subcritical. -/
theorem singleCutExponent (q r n : Int)
    (h₁ : 2*q+r<n) (h₂ : 2*q<r) : 4*q<n := by omega

/-- At the critical phase scale b=N^(1/2), the tail radius exponent
would have to exceed N itself. -/
theorem criticalTail (b r n : Int) (h : 2*b=n) (ht : 2*b<r) : n<r := by omega

/-- Exact scaled diagonal and off-diagonal counts for a uniform ordered pair. -/
theorem pairCovarianceFinite : ∀ n : Fin 13,
    n.val ≥ 2 → 2*(n.val-1)+2=2*n.val := by decide

/-- Multiscale sufficient phase exponent 3/2 times epsilon exceeds a clock
exponent exactly when 3s>2n after clearing denominators. -/
theorem dyadicExponent (s n : Int) (h : 3*s>2*n) : 2*n-3*s<0 := by omega

end Bgs.NativeDiffusePhaseRateLimitFinite
#print axioms Bgs.NativeDiffusePhaseRateLimitFinite.singleCutExponent
#print axioms Bgs.NativeDiffusePhaseRateLimitFinite.criticalTail
#print axioms Bgs.NativeDiffusePhaseRateLimitFinite.pairCovarianceFinite
#print axioms Bgs.NativeDiffusePhaseRateLimitFinite.dyadicExponent
