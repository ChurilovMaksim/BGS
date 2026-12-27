import Std.Tactic

/-! Exact algebraic and finite Jensen kernels for the sharp operational
threshold. This does not formalize the magnetic spectrum, the asymptotic
comparison of the two channels, or complex Hilbert-space Jensen in Lean. -/
namespace Bgs.SharpWeakHaarFinite

set_option maxHeartbeats 0

def sqList (l : List Nat) : List Nat := l.map (fun x => x^2)

theorem twoSquares (x y : Nat) : 2*x*y ≤ x^2+y^2 := by
  rcases Nat.le_total x y with h | h
  · have hy : y=x+(y-x) := by omega
    let d:=y-x
    have e : x^2+(x+d)^2=2*x*(x+d)+d^2 := by grind
    have h' : y=x+d := hy
    rw [h']; omega
  · have hx : x=y+(x-y) := by omega
    let d:=x-y
    have e : (y+d)^2+y^2=2*(y+d)*y+d^2 := by grind
    have h' : x=y+d := hx
    rw [h']; omega

theorem finiteCross (x : Nat) (l : List Nat) :
    2*x*l.sum ≤ l.length*x^2+(sqList l).sum := by
  induction l with
  | nil => simp [sqList]
  | cons y ys ih =>
    simp only [List.sum_cons, List.length_cons, sqList, List.map_cons]
    have h := twoSquares x y
    have e : 2*x*(y+ys.sum) = 2*x*y+2*x*ys.sum := by grind
    have e' : (ys.length+1)*x^2=ys.length*x^2+x^2 := by grind
    change 2*x*ys.sum ≤ ys.length*x^2+(ys.map (fun x => x^2)).sum at ih
    omega

theorem finiteSquare (l : List Nat) :
    l.sum^2 ≤ l.length*(sqList l).sum := by
  induction l with
  | nil => simp [sqList]
  | cons x xs ih =>
    change (x+xs.sum)^2 ≤ (xs.length+1)*(x^2+(sqList xs).sum)
    have h := finiteCross x xs
    have e : (x+xs.sum)^2=x^2+2*x*xs.sum+xs.sum^2 := by grind
    have g : (xs.length+1)*(x^2+(sqList xs).sum)=
      x^2+xs.length*x^2+(sqList xs).sum+xs.length*(sqList xs).sum := by grind
    omega

/-- Cleared-denominator fourth Jensen inequality for arbitrary finite lists
of natural scalar amplitudes (also applies to nonnegative rational amplitudes
after common-denominator scaling). The analytic manuscript additionally uses
the ordinary triangle inequality for complex traces. -/
theorem finiteFourth (l : List Nat) :
    l.sum^4 ≤ l.length^3*(sqList (sqList l)).sum := by
  have h := finiteSquare l
  have a := Nat.mul_le_mul h h
  have b := finiteSquare (sqList l)
  have lengthEq : (sqList l).length=l.length := by simp [sqList]
  rw [lengthEq] at b
  have c := Nat.mul_le_mul_left (l.length^2) b
  calc
    l.sum^4 = l.sum^2*l.sum^2 := by grind
    _ ≤ (l.length*(sqList l).sum)*(l.length*(sqList l).sum) := a
    _ = l.length^2*(sqList l).sum^2 := by grind
    _ ≤ l.length^2*(l.length*(sqList (sqList l)).sum) := c
    _ = l.length^3*(sqList (sqList l)).sum := by grind

theorem genuineClock (k : Nat) (hk : k>0) :
    5*(41*k)<4*(55*k) ∧ 4*(55*k)<7*(41*k) ∧ 55*k=11*(5*k) := by omega

theorem nativeVarianceAndCriticalConstant :
    (6603300-112)*4000000=1650797*4000^2 ∧
    (2*55*1650797)*16400000=18158767*(41*4000000) ∧
    (55*1650797)*32800000=18158767*(41*4000000) ∧
    4*16400000=65600000 ∧
    36125*18158767 < 65600000*10000 ∧
    65600000*10000 < 36126*18158767 := by decide

/-- An elementary finite trace extraction: if an absolute trace lower bound
is supplied, subtracting two invariant dimensions cannot subtract a fraction
2/N^2 or 2/N in its place.  The bounds are scaled by a common denominator. -/
theorem traceNormalization (d rank err signal den : Nat)
    (hr : d=rank+2) (h : signal ≤ rank*err+2*den) :
    signal ≤ (d-2)*err+2*den := by
  have e : d-2=rank := by omega
  rw [e]; exact h

/-- Correct rank-one subtraction in the embedded one-body square test. -/
theorem oneBodyTraceNormalization (d rank err signal den : Nat)
    (hr : d=rank+1) (h : signal ≤ rank*err+den) :
    signal ≤ (d-1)*err+den := by
  have e : d-1=rank := by omega
  rw [e]; exact h

#print axioms finiteSquare
#print axioms finiteFourth
#print axioms oneBodyTraceNormalization
#print axioms genuineClock
#print axioms nativeVarianceAndCriticalConstant
#print axioms traceNormalization
end Bgs.SharpWeakHaarFinite
