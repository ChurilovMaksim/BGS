import Std
namespace PartialTraceReciprocalDensityFinite
/-- Cleared-denominator exact density deficit, for component intensity n/d. -/
theorem reciprocalDeficitIdentity (n d : Int) :
  2*d*(d+n)-4*d*n = (d-n)*(d+n)+(n-d)*(n-d) := by grind
/-- Summing the identity over components separates mean escape from variability. -/
theorem squaredVariationIdentity (x : Int) :
  (1+x)*(1+x)-4*x=(x-1)*(x-1) := by grind
/-- The nonnegative square proves the reciprocal local-count cap. -/
theorem localTailReciprocalCap (x : Int) :
  4*x ≤ (1+x)*(1+x) := by
  have h : 0 ≤ (x-1)*(x-1) := by
    rcases Int.le_total 0 (x-1) with hp | hn
    · exact Int.mul_nonneg hp hp
    · exact Int.mul_nonneg_of_nonpos_of_nonpos hn hn
  rw [← squaredVariationIdentity] at h
  omega
/-- Instantiating the scalar identity at density one: both terms vanish. -/
theorem exactUnitDensityDeficit (d : Int) :
  (d-d)*(d+d)+(d-d)*(d-d)=0 := by simp
/-- Combining the two positive rank surgery budgets after normalization. -/
theorem rankLinearBudget (a r s n C D : Nat) (hr : r≤C*n) (hs : s≤D*n) :
  a*r+a*s ≤ a*((C+D)*n) := by
  have h : r+s ≤ C*n+D*n := Nat.add_le_add hr hs
  rw [Nat.add_mul,←Nat.mul_add]
  exact Nat.mul_le_mul_left a h
end PartialTraceReciprocalDensityFinite
