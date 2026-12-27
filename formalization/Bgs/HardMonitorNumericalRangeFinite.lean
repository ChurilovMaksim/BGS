import Lean

/-! Exact finite arithmetic of the numerical-range transfer.  The native
colored subspace, Hermitian min--max, and asymptotic law are not formalized. -/
namespace Bgs.HardMonitorNumericalRangeFinite

/-- Scalar telescoping used both for defect energy and its polarized version. -/
def sumDrop (v : Nat → Rat) : Nat → Rat
  | 0 => 0
  | n+1 => sumDrop v n + (v n-v (n+1))

theorem defectTelescope (v : Nat → Rat) (m : Nat) :
    sumDrop v m+v m=v 0 := by
  induction m with
  | zero => simp only [sumDrop]; grind
  | succ m ih => simp only [sumDrop]; grind

def mass (u : Nat → Rat) : Nat → Rat
  | 0 => 0
  | n+1 => mass u n+(u (n+1))^2

def edges (u : Nat → Rat) : Nat → Rat
  | 0 => 0
  | n+1 => edges u n+u n*u (n+1)

/-- The path eigenvector recurrence yields the Rayleigh numerator with
its last boundary coefficient explicitly retained; no trigonometric oracle. -/
theorem pathRecurrence (u : Nat → Rat) (q : Rat) (u0 : u 0=0)
    (step : ∀j, q*u (j+1)=u j+u (j+2)) (m : Nat) :
    q*mass u m=2*edges u m+u m*u (m+1) := by
  induction m with
  | zero => simp only [mass,edges]; grind
  | succ m ih =>
    have h := step m
    have hu := congrArg (fun x : Rat => x*u (m+1)) h
    simp only [mass,edges]
    grind

theorem twoDirichlet (u : Nat → Rat) (q : Rat) (u0 : u 0=0)
    (step : ∀j, q*u (j+1)=u j+u (j+2)) (m : Nat) (uR : u (m+1)=0) :
    q*mass u m=2*edges u m := by
  have h := pathRecurrence u q u0 step m
  rw [uR] at h
  grind

/-- The raw Rayleigh deficit costs at most twice the common Gram error;
the denominator lower bound is handled separately by the proof. -/
theorem gramDeficit (rho b denominator numerator err : Rat)
    (h0 : 0≤rho) (h1 : rho≤1) (he : 0≤err)
    (upper : denominator≤b+err) (lower : rho*b-err≤numerator) :
    rho*denominator-numerator≤2*err := by
  have ht : 0≤b+err-denominator := by grind
  have hz : 0≤1-rho := by grind
  have a := Rat.mul_nonneg h0 ht
  have d := Rat.mul_nonneg hz he
  grind

/-- Rational form of the Bloch sphere identity used in the two-dimensional
proof of convexity. Surjectivity and finite-dimensional separation are analytic. -/
theorem blochNorm (a b c d : Int) :
    (2*(a*c+b*d))^2+(2*(a*d-b*c))^2+
       (a*a+b*b-c*c-d*d)^2=(a*a+b*b+c*c+d*d)^2 := by grind

/-- Each earlier vector and its two images remove at most three dimensions. -/
theorem deletionBudget (g j k K : Nat) (hj : j<k)
    (h : g+3*(k-1)<K) : g+3*j<K := by omega

/-- A nonzero scalar compression is not an eigenvector equation.
For the nilpotent two-shift and real vector (3,4), the expectation is
12/25 but the first coordinate of the shifted vector is zero. -/
theorem nonEigenCompression : (3:Int)*0+4*3=12 ∧ 3^2+4^2=25 ∧
    (25:Int)*0≠12*3 := by decide

#print axioms defectTelescope
#print axioms pathRecurrence
#print axioms twoDirichlet
#print axioms gramDeficit
#print axioms blochNorm
#print axioms deletionBudget
#print axioms nonEigenCompression
end Bgs.HardMonitorNumericalRangeFinite
