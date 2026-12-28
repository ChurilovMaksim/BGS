import Std
/-!
Finite algebraic kernels for the signed-cell and logarithmic curvature arguments.
This does not formalize Radon disintegration, analytic Floquet connections,
Hölder transfer, probability-limit theorems, the actual variance, or Sine2.
-/
namespace Bgs.NativeCurvatureBrownianFinite

def geom (b : Nat) : Nat → Nat
  | 0 => 0
  | n+1 => geom b n + b ^ n

/-- Domination even with three earlier coefficients in this integer lower model. -/
theorem geometricSlack (b : Nat) (hb : 4 ≤ b) (n : Nat) :
    3 * geom b n + 1 ≤ b ^ n := by
  induction n with
  | zero => simp [geom]
  | succ n ih =>
    have h : b^n * 4 ≤ b^n * b := Nat.mul_le_mul_left _ hb
    simp only [geom, Nat.pow_succ]
    omega

theorem largestUnmatchedDominates (larg earlier left right : Nat)
    (bound : earlier < larg) (negBound : right ≤ earlier) : larg + left ≠ right := by
  omega

theorem complexSidonFourth (m : Int) :
    2*m*(m-1)+m=2*m^2-m := by grind

theorem realSidonFourthScaled (m : Int) :
    3*m+6*m*(m-1)=6*m^2-3*m := by grind

theorem signedCellGoodMass (mass net budget : Nat)
    (polar : mass ≤ 2*net) (cap : net ≤ budget) : mass ≤ 2*budget := by omega

theorem signedCellsBadMass (mass err good bad cap : Nat)
    (partition : mass=good+bad) (badCap : bad≤2*err) (goodCap : good≤cap) :
    mass≤cap+2*err := by omega

theorem antipodesCancelNotVariation (n : Int) (hp : 0<n) :
    n+(-n)=0 ∧ 0<n+n := by omega

/-- Exact backward drift sign at two adjacent fibre coordinates after transport. -/
theorem backwardDrift (x y z xm ym zm c : Int)
    (hc : x+y+z=c) (hm : xm+ym+zm=c) : y-ym=(xm-x)+(zm-z) := by omega

/-- The compensator endpoints contain the backward bracket at minus m, not plus m. -/
theorem twoSidedEndpoint (xm xp ym zm c acc : Int)
    (hm : xm+ym+zm=c) (hs : acc=xm-xp) : c=acc+xp+ym+zm := by omega

def intBlock (a : Int → Int) (start : Int) : Nat → Int
  | 0 => 0
  | n+1 => intBlock a start n + a (start + (n:Int))

theorem telescopingBlock (a : Int → Int) (start : Int) (len : Nat) :
    intBlock (fun j => a j - a (j+1)) start len =
    a start - a (start+(len:Int)) := by
  induction len with
  | zero => simp [intBlock]
  | succ n ih =>
    simp only [intBlock, ih, Int.natCast_succ]
    have h : start + (n:Int) + 1 = start + ((n:Int) + 1) := by omega
    rw [h]
    omega

theorem bilateralTelescoping (a : Int → Int) (m : Nat) :
    intBlock (fun j => a j - a (j+1)) (-(m:Int)) (2*m) =
    a (-(m:Int)) - a (m:Int) := by
  rw [telescopingBlock]
  have h : -(m:Int) + ((2*m:Nat):Int) = (m:Int) := by omega
  rw [h]

theorem predecessorQuarterRotation (a b : Int) :
    a + (-a)=0 ∧ b+(-b)=0 := by omega

theorem radialFourthIndependent (d n : Int) :
    d*(3*n^2-2*n)+d*(d-1)*n^2=n^2*d*(d+2)-2*d*n := by grind

theorem annulusCardinality (m n : Nat) (hm : m≤n) :
    2*n-2*m=2*(n-m) := by omega

theorem twoSidedAnnulusVariance (a b m n : Nat) :
    (b-a)+(b-a)+(n-m)+(n-m)=2*(b-a)+2*(n-m) := by omega

theorem coboundaryWindowError (a b err bound : Int)
    (ha1 : -bound≤a) (ha2:a≤bound) (hb1:-bound≤b) (hb2:b≤bound)
    (h : err=a-b) : -2*bound≤err ∧ err≤2*bound := by omega

end Bgs.NativeCurvatureBrownianFinite

