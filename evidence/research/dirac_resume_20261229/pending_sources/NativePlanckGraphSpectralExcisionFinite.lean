import Lean

/-! Finite algebra for the actual Planck graph spectral excision. These
kernels do not formalize the analytic coherent propagation or Fejér bounds. -/
namespace Bgs.NativePlanckGraphSpectralExcisionFinite

/-- The two quadratic branches of the sampled cusp have the same second
finite difference, before the common denominator N². -/
theorem leftQuadraticSecond (m n : Int) :
  16*((4*m-5*n)^2-2*(4*(m-1)-5*n)^2+(4*(m-2)-5*n)^2)=512 := by grind

theorem rightQuadraticSecond (m n : Int) :
  16*((7*n-4*m)^2-2*(7*n-4*(m-1))^2+(7*n-4*(m-2))^2)=512 := by grind

/-- The central cusp's two derivative values and the full variation. -/
theorem cuspDerivativeVariation :
  (128: Int)-0 + (128-(-128)) + (0-(-128)) = 512 := by decide

/-- Sampled support is strictly positive in physical clock. -/
theorem supportPositive (m n : Int) (hn : n>0) (hm : 5*n < 4*m) : m>0 := by omega

/-- Exact normalization of the one-incidence budget in dimension k=2. -/
theorem pairIncidenceNormalization (n b : Nat) :
  n^2 * (b*n) = b*n^3 := by grind

/-- Exact normalization in arbitrary fixed tensor degree, with p=k-1. -/
theorem tensorIncidenceNormalization (n b p : Nat) :
  n^2 * (b*n^p) = b*n^(p+2) := by
  rw [Nat.pow_add]
  grind

/-- The abstract clustered tight-frame model has exactly N² columns. -/
theorem tightFrameCount (n r : Nat) (hr : r≤n) :
 n*r + n*(n-r)=n^2 := by
  rw [← Nat.mul_add]
  have he : r+(n-r)=n := by omega
  rw [he, Nat.pow_two]

end Bgs.NativePlanckGraphSpectralExcisionFinite

#print axioms Bgs.NativePlanckGraphSpectralExcisionFinite.leftQuadraticSecond
#print axioms Bgs.NativePlanckGraphSpectralExcisionFinite.rightQuadraticSecond
#print axioms Bgs.NativePlanckGraphSpectralExcisionFinite.cuspDerivativeVariation
#print axioms Bgs.NativePlanckGraphSpectralExcisionFinite.supportPositive
#print axioms Bgs.NativePlanckGraphSpectralExcisionFinite.pairIncidenceNormalization
#print axioms Bgs.NativePlanckGraphSpectralExcisionFinite.tensorIncidenceNormalization
#print axioms Bgs.NativePlanckGraphSpectralExcisionFinite.tightFrameCount
