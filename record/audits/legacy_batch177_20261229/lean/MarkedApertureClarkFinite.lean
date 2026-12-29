import Lean

/-! Exact finite rational subkernels for the marked aperture comparison.
The matrix statement clears the Schur covariance without commuting
the incoming boundary matrix. The Herglotz estimate is an elementary
positive-real half-plane test after clearing its positive denominator.
The full analytic or microscopic limit is not formalized here. -/
namespace Bgs.MarkedApertureClarkFinite

structure MatTwo where
  a : Rat
  b : Rat
  c : Rat
  d : Rat
  deriving DecidableEq

def I : MatTwo := ⟨1,0,0,1⟩
def sub (x y : MatTwo) : MatTwo :=
  ⟨x.a-y.a, x.b-y.b, x.c-y.c, x.d-y.d⟩
def mul (x y : MatTwo) : MatTwo :=
  ⟨x.a*y.a+x.b*y.c, x.a*y.b+x.b*y.d,
   x.c*y.a+x.d*y.c, x.c*y.b+x.d*y.d⟩

/-- Cleared ordered resolvent covariance, valid before any inverse
identity is substituted: the entire error factors through I-LG. -/
theorem orderedSchurCorrection (l g b : MatTwo) :
    sub (mul l (sub I (mul (sub g I) (sub b I)))) (sub I (mul (sub I l) b)) =
      mul (sub I (mul l g)) (sub b I) := by
  cases l; cases g; cases b
  simp [mul, sub, I, MatTwo.mk.injEq]
  grind

/-- Transposition of the factor order is not permitted even in real
dimension two with an orthogonal boundary rotation. -/
theorem noncommutingRotation :
    let s : MatTwo := ⟨(1 : Rat)/2,0,0,0⟩
    let b : MatTwo := ⟨0, -1, 1, 0⟩
    mul s b ≠ mul b s := by
  simp [mul, MatTwo.mk.injEq]
  <;> grind

/-- Four times the real-part numerator of w/(t+w), minus its
denominator, in w=x+iy. -/
theorem clearedPositiveReal (x y t : Rat) :
    4*(x*x+y*y+t*x)-((x+t)*(x+t)+y*y) =
      3*x*x+2*t*x+3*y*y-t*t := by grind

theorem positiveTailNumerator (x y t : Rat)
    (hx : 0 ≤ x) (ht : 0 ≤ t) (hy : t*t ≤ y*y) :
    (x+t)*(x+t)+y*y ≤ 4*(x*x+y*y+t*x) := by
  have hxx : 0 ≤ x*x := Rat.mul_nonneg hx hx
  have htx : 0 ≤ t*x := Rat.mul_nonneg ht hx
  have hyy : 0 ≤ y*y := by
    have := Rat.mul_nonneg ht ht
    grind
  grind

end Bgs.MarkedApertureClarkFinite
