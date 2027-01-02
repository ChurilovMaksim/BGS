import Std
/-! Finite algebraic kernels of the all-clock argument, not axioms for semiclassical convergence. -/
namespace Bgs.CenteredReturn
def cdet (x y z w : Int) := x*w-y*z
/-- The nonzero Pell determinant uses the two columns u, Lu. -/
theorem pellBasis (x y : Int) : cdet x y (3*x-4*y) (-2*x+3*y) = 4*y*y-2*x*x := by
  simp [cdet]; grind
/-- Recover both undivided entries in an arbitrary row of T from its action on u and Lu,
with the explicit integer multiples that are lost if one divides modulo N. -/
theorem undividedRow (a b x y z w v h N j k : Int)
    (hu : a*x+b*y=v+N*j) (hz : a*z+b*w=h+N*k) :
  cdet x y z w*a = v*w-h*y + N*(j*w-k*y) ∧
  cdet x y z w*b = x*h-z*v + N*(x*k-z*j) := by
    simp [cdet]; constructor <;> grind
/-- Scalar alternative: precisely the reduced modulus and no implication at modulus N. -/
theorem scalarLowerMod (q d M a b j : Int) (hq : q≠0)
    (h : (q*d)*(a-b)=(q*M)*j) : d*(a-b)=M*j := by
  apply Int.eq_of_mul_eq_mul_left hq; grind
/-- Every entry of P is divisible by the p-part of the *unreduced* denominator. -/
theorem pcontent (q d M a p k : Int) (h : (q*d)*a=p+q*M*k) :
    ∃ z, p=q*z := by exact ⟨d*a-M*k, by grind⟩
/-- The affine cocycle on the real cover, represented algebraically componentwise in
an eigenbasis; this step does not use a self-map of the quotient torus. -/
theorem centerLift (f : Int→Int) (g : Int→Int) (lam c t : Int)
    (h : ∀ x, f (g x)=lam*f x+c) (hc : c=t-lam*t) (x : Int) :
    f (g x)-t=lam*(f x-t) := by have hx:=h x;grind
def iter (g : Int→Int) (x : Int) : Nat→Int
 | 0 => x
 | n+1 => g (iter g x n)
/-- Exact iteration in both directions; use g or its inverse for the two eigenlines. -/
theorem iterateLift (g f : Int→Int) (lam : Int) (h : ∀ x, f (g x)=lam*f x) (x : Int) :
    ∀ n : Nat, f (iter g x n)=lam^n*f x := by
  intro n; induction n with
  | zero=>simp [iter]
  | succ n ih=>simp only [iter,h,ih,Int.pow_succ];grind
/-- On one real eigenline a uniformly bounded bi-infinite geometric orbit is zero:
the elementary growth portion is made explicit for integer expansion pairs. -/
theorem boundedDoubles (y C : Nat) (h : ∀ n, 2^n*y≤C) : y=0 := by
  have hh : ∀ j : Nat, j<2^j := by
    intro j; induction j with
    | zero=>simp
    | succ k ih=>rw [Nat.pow_succ]; omega
  by_cases hy : y=0
  · exact hy
  have yy : 1≤y := by omega
  have cmp:=Nat.mul_le_mul_left (2^C) yy
  simp only [Nat.mul_one] at cmp
  have hz:=h C; have hh':=hh C; omega
/-- Centering an adaptive complex amplitude: <s X,Y>=|s|² when s=<X,Y>,
using ordinary exact real/imaginary polynomial coordinates. -/
def zstar (a b c d : Int) : Int×Int := (a*c+b*d,a*d-b*c)
theorem adaptiveSquare (a b : Int) : zstar a b a b=(a*a+b*b,0) := by
  simp [zstar]; grind
/-- Expand t((B-sI)*D(B-sI)D*) in coordinates after cyclicity, with s=t(B),
t(s*B)=|s|², t(D s D*)=s. -/
theorem centeredCorrelation (r i a b : Int) :
  (r-(a*a+b*b)-(a*a+b*b)+(a*a+b*b),i-0-0+0)=(r-(a*a+b*b),i) := by simp
/-- No empty-label mass survives a true removal of the scalar Fourier component. -/
def eraseZero (f : Int×Int → Int) (p : Int×Int) := if p=(0,0) then 0 else f p
theorem zeroExcluded (f : Int×Int → Int) (p : Int×Int) (hp : eraseZero f p≠0) :
    p≠(0,0) ∧ f p≠0 := by
    by_cases h : p=(0,0) <;> simp_all [eraseZero]
#print axioms pellBasis
#print axioms undividedRow
#print axioms scalarLowerMod
#print axioms pcontent
#print axioms centerLift
#print axioms iterateLift
#print axioms boundedDoubles
#print axioms adaptiveSquare
#print axioms centeredCorrelation
#print axioms zeroExcluded
end Bgs.CenteredReturn
