import Std
namespace ReciprocalTransportFinite
/-- The nonnegative square is the local reciprocal weight cap after clearing
    denominators, both for row sums and bin-adapted column sums. -/
theorem capIdentity (x : Int) : (1+x)*(1+x)-4*x=(x-1)*(x-1) := by grind
theorem capBound (x : Int) : 4*x ≤ (1+x)*(1+x) := by
  have h : 0 ≤ (x-1)*(x-1) := by
    rcases Int.le_total 0 (x-1) with hp | hn
    · exact Int.mul_nonneg hp hp
    · exact Int.mul_nonneg_of_nonpos_of_nonpos hn hn
  rw [←capIdentity] at h
  omega
/-- Squared relative velocity costs at most twice each one-body velocity square. -/
theorem velocityIdentity (x y : Int) :
  2*(x*x+y*y)-(x-y)*(x-y)=(x+y)*(x+y) := by grind
theorem relativeVelocityBound (x y : Int) : (x-y)*(x-y) ≤ 2*(x*x+y*y) := by
  have h : 0 ≤ (x+y)*(x+y) := by
    rcases Int.le_total 0 (x+y) with hp | hn
    · exact Int.mul_nonneg hp hp
    · exact Int.mul_nonneg_of_nonpos_of_nonpos hn hn
  rw [←velocityIdentity] at h
  omega
/-- Cross-derivative product cap, a direct cleared-square identity. -/
theorem crossDerivativeIdentity (x y : Int) : x*x+y*y-2*x*y=(x-y)*(x-y) := by grind
/-- Pairwise cancellation uses a symmetric exchange: reversing the signed
    displacement preserves its squared cost. -/
theorem exchangeSquared (d : Int) : d*d+(-d)*(-d)=2*d*d := by grind
end ReciprocalTransportFinite
