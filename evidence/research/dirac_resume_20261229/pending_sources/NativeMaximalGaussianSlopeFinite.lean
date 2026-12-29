import Lean

/-! Finite core of the maximal common covariance kernel: two consecutive exact
    additive observation periods force each abstract finite-grid time profile to
    be linear on the full nonnegative grid. Also certifies ideal-cluster bookkeeping.
    No distributional or fixed-map asymptotics are asserted here. -/
namespace Bgs.NativeMaximalGaussianSlopeFinite

def slope (x : Rat) : Nat → Rat
 | 0 => 0
 | n+1 => slope x n+x

theorem diffPeriodUnitStep (f : Nat → Rat) (p : Nat)
 (h : ∀ n, f (n+p) = f n+f p)
 (h1 : ∀ n, f (n+(p+1)) = f n+f (p+1)) (n : Nat) :
 f (n+1)=f n+f 1 := by
 have ha := h (n+1)
 have hb := h1 n
 have hc := h 1
 have hx : n+1+p=n+(p+1) := by omega
 have hy : 1+p=p+1 := by omega
 rw [hx] at ha
 rw [hy] at hc
 grind

theorem allGridAdditive (f : Nat → Rat) (p : Nat) (hz : f 0=0)
 (h : ∀ n, f (n+p) = f n+f p)
 (h1 : ∀ n, f (n+(p+1)) = f n+f (p+1)) (n : Nat) :
 f n=slope (f 1) n := by
 induction n with
 | zero => exact hz
 | succ n ih => rw [diffPeriodUnitStep f p h h1 n,ih]; rfl

theorem doublePopulation (d e : Nat) (h : e ≤ d) :
 (d-e)+4*e = 3*(d+e)-2*d := by omega

theorem normalizedPeriodVariance (p : Rat) :
 p^2*(3-2*p)=p^2+2*p^2*(1-p) := by grind

theorem traceSlopeDecomposition (s t d : Rat) (hd : d≠0) :
 (s*d)*(t*d)/d^2=s*t := by grind

theorem sparseCountBoundary (r q before after : Nat)
 (h₁ : before ≤ after + 2*q*r) (h₂ : after ≤ before + 2*q*r) :
 before - after ≤ 2*q*r ∧ after - before ≤ 2*q*r := by omega

end Bgs.NativeMaximalGaussianSlopeFinite
