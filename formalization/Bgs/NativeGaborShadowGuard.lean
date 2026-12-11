import Std
/-! Exact two-dimensional homological/divisor algebra for the comparison of
true-periodic Gabor tubes with Fourier winding classes. Operator/analytic
claims are not formalized. -/
namespace Bgs.NativeGaborShadow

structure Z2 where
  a : Int
  b : Int
  c : Int
  d : Int
deriving DecidableEq, Repr

def I : Z2 := ⟨1,0,0,1⟩
def Z : Z2 := ⟨0,0,0,0⟩
def L : Z2 := ⟨3,-4,-2,3⟩
def mul (X Y : Z2) : Z2 :=
 ⟨X.a*Y.a+X.b*Y.c,X.a*Y.b+X.b*Y.d,X.c*Y.a+X.d*Y.c,X.c*Y.b+X.d*Y.d⟩
def add (X Y : Z2) : Z2 := ⟨X.a+Y.a,X.b+Y.b,X.c+Y.c,X.d+Y.d⟩
def sub (X Y : Z2) : Z2 := ⟨X.a-Y.a,X.b-Y.b,X.c-Y.c,X.d-Y.d⟩
def det (X : Z2) := X.a*X.d-X.b*X.c

theorem distribute (X Y B : Z2) :
    mul (add X Y) B = add (mul X B) (mul Y B) := by
    cases X; cases Y; cases B
    unfold mul add
    congr 1 <;> grind

theorem unitIncrement (P B : Z2) :
    add (sub P I) (mul P (sub B I)) = sub (mul P B) I := by
    cases P; cases B
    unfold I sub add mul
    congr 1 <;> grind

def pow (B : Z2) : Nat → Z2
  | 0 => I
  | n+1 => mul (pow B n) B

def geom (B : Z2) : Nat → Z2
  | 0 => Z
  | n+1 => add (geom B n) (pow B n)

/-- Applies to B=L^d. The geometric sum is the actual integer multiplier
sending a d-clock winding to its repeated m-clock winding. -/
theorem geometric (B : Z2) (n : Nat) :
    mul (geom B n) (sub B I) = sub (pow B n) I := by
  induction n with
  | zero =>
    cases B
    unfold geom pow mul sub Z I
    congr 1 <;> grind
  | succ n ih =>
    change mul (add (geom B n) (pow B n)) (sub B I) = sub (mul (pow B n) B) I
    rw [distribute, ih, unitIncrement]

def trans (B : Z2) := Z2.mk B.a B.c B.b B.d
theorem nativeGram : det (add I (mul L (trans L))) = 40 := by decide
theorem repetitionMargin : 29^3 > 36*5^3 := by decide
#print axioms geometric
#print axioms nativeGram
#print axioms repetitionMargin
end Bgs.NativeGaborShadow
