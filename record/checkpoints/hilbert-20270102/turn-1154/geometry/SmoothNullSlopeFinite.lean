import Lean

/-! Exact finite discrete diagnostics only, not a proof of Fourier quadrature,
of the native dynamical hypotheses, or any limit. -/
namespace Bgs.SmoothNullSlope

/-- Twice-clock sample ratio common to each parity template. -/
theorem parityCancel (q m n : Int) :
    (q*(m*m))*(n*n)-(q*(n*n))*(m*m)=0 := by grind

/-- Numerator of the two-clock CUE ensemble plateau increment before cancellation. -/
theorem squareDifference (m N : Int) :
    N*((m+2)*(m+2)-m*m)=4*N*(m+1) := by grind

/-- Numerator of the physical diagonal increment, and its separation from a constant N. -/
theorem diagonalDifference (m : Int) :
    m*((m+2)*(m+2))-(m+2)*(m*m)=2*m*(m+2) := by grind
theorem slopeDifference (m N : Int) :
    (N-m)*((m+2)*(m+2))-(N-(m+2))*(m*m)
      =2*((2*m+2)*N-m*(m+2)) := by grind

/-- Positivity of t+t'−tt' on the physical band via t+t'−tt'=1−(t−1)(t'−1).
All entries here are scaled by a common denominator D. -/
theorem bandProductIdentity (x y D : Int) :
    (x+y)*D-x*y = D*D - (x-D)*(y-D) := by grind
theorem bandStrictGuard (n k : Nat) (hn:0<n) (hk:16*k≤9*n) : k<n := by omega

/-- An odd alias is negative on the shifted parity lattice, an even one positive.
This finite identity must not set the two independent native coefficients equal. -/
theorem signedParitySplit (u v a b : Int) :
    (u+v)*a+(u-v)*b=(a+b)*u+(a-b)*v := by grind

/-- Odd finite difference with spacing two cancels a complete finite telescoping
calibration, not a chosen random term in an individual amplitude. -/
def differences (q : Nat → Int) : Nat → Int
| 0 => 0
| n+1 => differences q n + q (n+1)-q n
theorem sumDifferences (q : Nat → Int) (n : Nat) : differences q n=q n-q 0 := by
  induction n with
  | zero => simp [differences]
  | succ n ih => simp only [differences, ih]; omega

#print axioms parityCancel
#print axioms squareDifference
#print axioms diagonalDifference
#print axioms slopeDifference
#print axioms bandProductIdentity
#print axioms bandStrictGuard
#print axioms signedParitySplit
#print axioms sumDifferences
end Bgs.SmoothNullSlope
