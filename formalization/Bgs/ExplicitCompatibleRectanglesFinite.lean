import Std

/-! Exact finite supporting kernels. The analytic physical equidistribution result, quantifier
elimination theorem and Sine process convergence are not formalized in this file. -/
namespace Bgs.ExplicitCompatibleRectanglesFinite

/-- Two-variable complete symmetric characters in the generating series normalization. -/
def complete (a b : Int) : Nat → Int
  | 0 => 1
  | n+1 => a^(n+1)+b*complete a b n

theorem completeFirstDifference (a b : Int) (n : Nat) :
    complete a b (n+1)-b*complete a b n=a^(n+1) := by
  simp [complete]

theorem completeSecondDifference (a b : Int) (n : Nat) :
    complete a b (n+1)-a*complete a b n=b^(n+1) := by
  induction n with
  | zero => simp [complete]; grind
  | succ n ih =>
    have h : complete a b (n+1)=a^(n+1)+b*complete a b n := rfl
    change a^(n+1+1)+b*complete a b (n+1)-a*complete a b (n+1)=b^(n+1+1)
    rw [Int.pow_succ a (n+1), Int.pow_succ b (n+1)]
    grind

theorem completeRecurrence (a b : Int) (n : Nat) :
    complete a b (n+2)=(a+b)*complete a b (n+1)-a*b*complete a b n := by
  have g:=completeFirstDifference a b n
  change a^(n+1+1)+b*complete a b (n+1)=_
  rw [Int.pow_succ a (n+1)]
  grind

/-- Full all-power compressed character formula in two eigenvalues, with both edge terms. -/
theorem newtonTwoRootsEveryPositivePower (a b : Int) (n : Nat) :
    ((n:Int)+2)*complete a b (n+2)-
    ((n:Int)+1)*(a+b)*complete a b (n+1)+
    (n:Int)*(a*b)*complete a b n=a^(n+2)+b^(n+2) := by
  have h:=completeRecurrence a b n
  have u:=completeFirstDifference a b n
  have v:=completeSecondDifference a b n
  rw [Int.pow_succ a (n+1), Int.pow_succ b (n+1)]
  grind

/-- Two alternate rooting dates yield exactly the same noncommuting two-by-two trace. -/
theorem traceCyclicTwo (a b c d e f g h : Int) :
    (a*e+b*g)+(c*f+d*h)=(e*a+f*c)+(g*b+h*d) := by grind

/-- Diagonal multiplication weights only the starting word in the block trace. -/
theorem startMaskTraceTwo (u v a b c d e f g h : Int) :
    u*((a*e+b*g)+(c*f+d*h))+v*((e*a+f*c)+(g*b+h*d))=
      (u+v)*((a*e+b*g)+(c*f+d*h)) := by grind

theorem noncommutingMarkedTraceCounterexample :
    (1:Int)*((1*0+0*1)+(0*0+0*0)) +
      0 * ((1*1+0*0)+(0*0+0*0)) ≠
    0 * ((1*0+0*1)+(0*0+0*0)) +
      1 * ((1*1+0*0)+(0*0+0*0)) := by decide

/-- Fixed-height coefficient tail in integer-scaled reciprocal-root comparison. -/
def geom (q : Nat) : Nat → Nat
 | 0 => 0
 | n+1 => q*geom q n+1

theorem heightTailBelowLeadingPower (H q : Nat) (hq : H+2≤q) (n : Nat) :
    H*geom q n < q^n := by
  induction n with
  | zero => simp [geom]
  | succ n ih =>
    have z : q*(H*geom q n+1)≤q*(q^n) := Nat.mul_le_mul_left q ih
    rw [Nat.pow_succ]
    change H*(q*geom q n+1)<_
    have e : q*(H*geom q n+1)=H*(q*geom q n)+q := by grind
    have d : H*(q*geom q n+1)=H*(q*geom q n)+H := by grind
    have s : q^n*q=q*q^n := Nat.mul_comm _ _
    omega

theorem stabilizerDistanceToScalar (u v d : Int) (h : u^2+v^2=d^2) :
    (d-u)^2+v^2+(-d-u)^2+v^2=4*d^2 := by grind

theorem diagonalPrismEnergy (n b t e bad : Nat)
    (hbad : b*t^2≤e) (hcost : bad≤n+4*b) :
    bad*t^2≤n*t^2+4*e := by
  have z:=Nat.mul_le_mul_right (t^2) hcost
  have w:=Nat.mul_le_mul_left 4 hbad
  have d : (n+4*b)*t^2=n*t^2+4*(b*t^2) := by grind
  omega

theorem twoFrameAnchor (a b : Int) : (a+b)^2≤2*(a^2+b^2) := by
  have z:=Int.sq_nonneg (a-b)
  have e : 2*(a^2+b^2)-(a+b)^2=(a-b)^2 := by grind
  omega

theorem conditionalCountSandwich (a b c h w : Nat)
    (hlo : a≤c) (hhi : c≤b) (hgap : b≤a+h) (hden : w≤a) :
    w≤c ∧ c≤a+h := by omega

theorem relativeBoundaryPad (m q p : Nat) (hq : q=2*p+1) (hm : q≤m) :
    (m-q+1)+(q-1)=m := by omega

theorem sameClockPigeonholeDistance (u v j k d : Int)
    (hu : d*j≤u) (hu' : u<d*(j+1)) (hv : d*j≤v) (hv' : v<d*(j+1))
    (h : k=u-v) : -d<k ∧ k<d := by
  have z : d*(j+1)=d*j+d := by grind
  omega

theorem commonOriginArcWidth (l u e t : Int)
    (h₁ : -e≤l) (h₂ : u≤e) : (u+t)-(l-t)≤2*e+2*t := by omega

theorem nativeDualQuadraticForm (x y : Int) :
    2*(3*x+2*y)^2-(4*x+3*y)^2=2*x^2-y^2 := by grind

theorem nativeCompatibleDeterminant (a b : Int) (h : a^2-8*b^2=1) :
    (a-1)^2-(2*b)*(4*b)=2-2*a := by grind

end Bgs.ExplicitCompatibleRectanglesFinite
