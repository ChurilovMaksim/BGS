import Std
/-! Exact root and shell-algebra constituents of the positive measurement and
the polynomial-time canonical inverse. Analytic concentration and asymptotic
native marked transport are referenced and proved in the source texts. -/
namespace BGS.PositivePortCertificate

/-- Eliminate both nonpositive knots of the one-coordinate Weyl specialization.
The parameter h is N-1; a,b are the distinct original holes. -/
theorem twoKnotCancellation (m h a b : Rat) :
 h*m*(m+a-b)*(m+a)-a*b*(2*m+a-b)*(m-b+h) =
 (m-b)*(h*m^2+a*(h-b)*(2*m+a-b)) := by grind

/-- Increasing the product uv at fixed sum s increases the shell ratio.
This is before the strictly positive denominators are divided out. -/
theorem productSlope (t s p q : Rat) :
 (t*t+q*(2*t-1+s))*(t*t+t*s+p) -
 (t*t+p*(2*t-1+s))*(t*t+t*s+q) =
 (q-p)*((2*t-1+s)*(t*t+t*s)-t*t) := by grind

/-- Right-edge exact square cancellation at u=1, v=s-1. -/
theorem upperShellEdge (t s : Rat) :
 t^2+(s-1)*(2*t-1+s)=(t+s-1)^2 := by grind

/-- The order on all real feasible u,v forces p≥s-1. -/
theorem feasibleProduct (u v : Rat) (hu :u≤1) (hv : v≤1) : u+v-1≤u*v := by
 have hp : (1-u)*(1-v)≥0 := Rat.mul_nonneg (by grind) (by grind)
 grind

/-- The minimum over the lower edge is its endpoint at s=1. -/
theorem lowEdgeDebt (t s : Rat) :
 2*t*(t+1)-(2*t-1+s)*(t+s)=(1-s)*(3*t+s) := by grind

/-- The high-edge excess in the reduced expression is exactly s-1. -/
theorem highEdgeDebt (t s : Rat) :
 2*(t+s-1)-(2*t-1+s)=s-1 := by grind

/-- The first coordinate of the inserted negative knot is genuinely below zero. -/
theorem onlyExteriorAboveBelow (N m a b : Int) (hm : N≤m)
 (ha : 0≤a) (hb : b<N) : b-m<0 ∧ N≤a+m := by omega

/-- Averaging any Laurent polynomial with frequencies in [-m,m] over this grid
admits no nonzero divisible frequency; this is the integer part of exact DFT. -/
theorem gridNoAlias (M j z : Int) (hM : 0≤M) (hj : -M≤j ∧ j≤M)
 (hz : j=(M+1)*z) : j=0 := by
 by_cases h : z=0
 · simp [h] at hz
   exact hz
 · by_cases s : 0<z
   · have q : 0≤z-1 := by omega
     have pp : (M+1)*(z-1)≥0 := Int.mul_nonneg (by omega) q
     have he : (M+1)*(z-1)=(M+1)*z-(M+1) := by grind
     omega
   · have q : 0≤-z-1 := by omega
     have pp : (M+1)*(-z-1)≥0 := Int.mul_nonneg (by omega) q
     have he : (M+1)*(-z-1)= -((M+1)*z)-(M+1) := by grind
     omega

/-- Trace-free projective second design normalization, retaining the removed scalar. -/
theorem traceFreeRayNormalization (n v grad trh : Rat)
 (h : n*(n+1)*v=grad+trh^2) (ht : trh=0) :
 n*(n+1)*v=grad := by grind

/-- If all allowed completions have bounded defects, then so does the actual one,
without sampling or assuming independence of the errors. -/
theorem pathwiseEnvelope (a b A B : Rat) (ha : a≤A) (hb : b≤B) :
 a+b≤A+B := by grind

/-- Reverse triangle comparison simultaneously transfers both measured amplitude errors. -/
theorem noisyPassing (a b A B e : Rat) (ha : a≤A+e) (hb : b≤B+e) :
 a+b≤A+B+2*e := by grind

/-- Two-sided interlacing difference does not require the separate quantities to vanish. -/
theorem targetFromDifference (v u m : Rat) (hv : v-u=0) (hu :u=m) :
 v=m := by grind

end BGS.PositivePortCertificate
