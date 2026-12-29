import Lean

/-! Finite algebra for zero-mean logarithms and the replicated radial comparator.
No claim of formalizing Herglotz, Jensen, Sine point-process convergence or weak
limit arguments. -/
namespace Bgs.ReciprocalRadialEscapeFinite

/-- Equal positive and negative logarithmic parts at mean zero. -/
theorem logMass (p n : Rat) (h : p-n=0) : p+n=2*n := by grind

/-- The two widths combine into a positive integrable smoothing kernel. -/
theorem positiveKernelNumerator (a t : Rat) :
  4*a*(4*a*a+t)-4*a*(a*a+t)=12*a*a*a := by grind

/-- Exact scaling arithmetic for repetition of a degree-m motif K times. -/
theorem replicateIndex (m k : Nat) : (m*k)^2=m^2*k^2 := by grind

/-- Clearing denominators in the rescaled reciprocal-energy equality. -/
theorem replicateEnergy (m k em en : Rat) (h : k*k*en=em) :
 (m*k)*(m*k)*en=m*m*em := by
  calc
   (m*k)*(m*k)*en = (m*m)*(k*k*en) := by grind
   _ = m*m*em := by rw [h]

end Bgs.ReciprocalRadialEscapeFinite
