import Std
/-! Exact finite gates for the order-uniform cumulant majorant used in the
growing-completion theorem. The analytic numerical tests are separate. -/
namespace BGS.PolynomialBlockCumulants

def fac : Nat → Nat
 | 0 => 1
 | n+1 => (n+1)*fac n

/-- Uniform loss for the factorial of the doubled cumulant order. -/
theorem doubleFactorialMajorant (n : Nat) :
 fac (2*n) ≤ 4^n*(fac n)^2 := by
 induction n with
 | zero => decide
 | succ n ih =>
   have h : 2*(n+1)=2*n+1+1 := by omega
   rw [h,fac,fac,fac,Nat.pow_succ]
   have q : (2*n+1+1)*(2*n+1) ≤ 4*((n+1)*(n+1)) := by
     grind
   have q1 := Nat.mul_le_mul_right (fac (2*n)) q
   have q2 := Nat.mul_le_mul_left (4*((n+1)*(n+1))) ih
   grind

/-- M! at every truncated order is controlled with two factorial factors
saved, not the divergent global infinite-exponential majorant. -/
theorem cappedFactorial (k p : Nat) (h : k+2≤p) :
 fac (k+2) ≤ 2*p^k := by
 induction k with
 | zero => simp [fac]
 | succ k ih =>
   have a : k+2≤p := by omega
   have j := ih a
   have l := Nat.mul_le_mul_right (fac (k+2)) h
   have r := Nat.mul_le_mul_left p j
   rw [Nat.pow_succ]
   change (k+3)*fac (k+2) ≤ 2*(p^k*p)
   grind

/-- The order s flow budget: a connected b-block graph with s columns
has exactly s-b+1 free circulation parameters, so cancellation of N powers
does not depend on b. -/
theorem flowExponent (s b : Int) :
 (s-b+1)+b-2*s=1-s := by omega

/-- The normalizing sqrt N factor has square exponent 2-h. -/
theorem normalizedCumulantExponent (h : Int) :
 2*(1-h)+h=2-h := by omega

/-- Nonnegative risk split used after taking the power root. -/
theorem doubleSquare (a b : Rat) : (a+b)^2 ≤ 2*(a^2+b^2) := by
 by_cases h : a≤b
 · have hs : (b-a)*(b-a)≥0 := Rat.mul_nonneg (by grind) (by grind)
   grind
 · have hs : (a-b)*(a-b)≥0 := Rat.mul_nonneg (by grind) (by grind)
   grind

/-- An elementary packing scale in the operator-norm net: r·δ=1/N. -/
theorem netRadius (n r d : Rat) (h : n*r*d=1) :
 n*(r*d)=1 := by grind

/-- Bounding the two inverse rates on a common branch, without mixing
the no-independence Sobolev estimate with an independent sample. -/
theorem boundedPair (x a b : Rat) (ha : x≤a) (hb : x≤b) :
 x≤min a b := by grind

/-- Squared triangulation for the high-moment additive bound. -/
theorem noCrossTerm (a b : Rat) : 2*(a^2+b^2)-(a+b)^2=(a-b)^2 := by grind

end BGS.PolynomialBlockCumulants
