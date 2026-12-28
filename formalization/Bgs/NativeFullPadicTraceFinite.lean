import Lean

/-! Exact finite arithmetic kernels of TRACE-2062. These check
divisibility of fixed-affine trace conditions, closure of congruence
under polynomial multiplication and summation, and the conservative
factorial valuation budget. They do not purport to formalize the local
completion, p-adic exponential or complex spectral comparison. -/
namespace Bgs.NativeFullPadicTraceFinite

/-- If the dilation difference and modulus are multiples of d, any
solution to the affine fixed-point congruence forces b to be a
multiple of d. No field assumption on the modulus. -/
theorem affineTraceNecessary (d a N x b u v q : Int)
    (ha : a=d*u) (hN : N=d*v) (hsol : a*x-b=N*q) :
    b=d*(u*x-v*q) := by
  grind

/-- Adding one step through the fixed-point coset stays a solution. -/
theorem affineTraceCoset (a d h N b x j k q : Int)
    (ha : a=d*k) (hN : N=d*h) (hs : a*x-b=N*q) :
    a*(x+h*j)-b=N*(q+k*j) := by
  grind

/-- Exact linear character increment in that coset. -/
theorem phaseCoset (a d u h N x bmid j : Int)
    (ha : a=d*u) (hN : N=d*h) :
    a*(x+h*j+bmid)-a*(x+bmid)=N*(u*j) := by
  grind

/-- Congruence is multiplicatively stable, the finite algebraic
ingredient of the divided-power word coefficient congruences. -/
theorem productCongruence (a b a' b' d u v : Int)
    (ha : a'=a+d*u) (hb : b'=b+d*v) :
    a'*b'-a*b=d*(a*v+b*u+d*u*v) := by
  grind

/-- Taking an integer-weighted sum preserves the same congruence. -/
theorem linearCongruence (a b a' b' r s d u v : Int)
    (ha : a'-a=d*u) (hb : b'-b=d*v) :
    r*a'+s*b'-(r*a+s*b)=d*(r*u+s*v) := by
  grind

/-- The conservative factorial bound 40 v ≤ j−1 implies the
needed linear p-adic valuation for each positive order. -/
theorem positiveValuationBudget (n j v : Int)
    (hn : 1≤n) (hj : 1≤j) (hv : 40*v≤j-1) :
    n≤j*n-v := by
  have hh : 0≤(j-1)*(n-1) := Int.mul_nonneg (by omega) (by omega)
  grind

/-- For j≥3 the same bound implies the quadratic valuation
budget; j=2 has v_41(2!)=0 and is immediate separately. -/
theorem quadraticValuationBudget (n j v : Int)
    (hn : 1≤n) (hj : 3≤j) (hv : 40*v≤j-1) :
    2*n≤j*n-v := by
  have hh : 0≤(j-2)*(n-1) := Int.mul_nonneg (by omega) (by omega)
  grind

theorem secondOrderValuation (n : Int) : 2*n-0=2*n := by omega

-- A rational scale q^-1 congruent to 1 modulo d is obtained from
-- q=1+d*k; the modular numerator relation uses no real size bound.
theorem rationalScaleNumerator (d k q : Int) (hq : q=1+d*k) :
    1-q=d*(-k) := by grind

end Bgs.NativeFullPadicTraceFinite
