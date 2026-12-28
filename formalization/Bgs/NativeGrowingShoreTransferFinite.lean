import Lean

/-! Exact finite universals used in the growing-shore proof. The physical
FUP, large-N estimates and prospective spectral conclusions are not formalized. -/
namespace Bgs.NativeGrowingShoreTransferFinite

structure Mat where
  a : Int
  b : Int
  c : Int
  d : Int

def add (x y : Mat) : Mat := ⟨x.a+y.a,x.b+y.b,x.c+y.c,x.d+y.d⟩
def mul (x y : Mat) : Mat :=
 ⟨x.a*y.a+x.b*y.c, x.a*y.b+x.b*y.d,
  x.c*y.a+x.d*y.c, x.c*y.b+x.d*y.d⟩

structure Jet where
  base : Mat
  first : Mat
  rem : Mat

def total (x : Jet) := add x.base (add x.first x.rem)
def push (u x : Jet) : Jet :=
 ⟨mul u.base x.base,add (mul u.base x.first) (mul u.first x.base),
  add (mul (total u) x.rem) (add (mul (add u.first u.rem) x.first) (mul u.rem x.base))⟩

/-- Only one local remainder or two nonzero first differences are needed;
earlier accumulated remainder is multiplied by the entire true next step.
Matrix multiplication is genuinely ordered rather than assumed commutative. -/
theorem oneOrTwoReplacements (u x : Jet) : total (push u x)=mul (total u) (total x) := by
  cases u with | mk u v w =>
   cases x with | mk a b c =>
    simp only [total,push,add,mul]
    congr 1 <;> grind

def jets : List Jet → Jet → Jet
 | [],s => s
 | u::us,s => jets us (push u s)
def realRun : List Jet → Mat → Mat
 | [],s => s
 | u::us,s => realRun us (mul (total u) s)

theorem orderedTensorTelescope (us : List Jet) (s : Jet) :
    total (jets us s)=realRun us (total s) := by
  induction us generalizing s with
  | nil => rfl
  | cons u us ih => simp only [jets,realRun,ih,oneOrTwoReplacements]

/-- Uniform finite triangular vertical recursion: once its running-maximum
coefficient is at most 1/2 there is no arity-dependent recursive explosion. -/
theorem uniformVerticalAbsorption (T A c : Rat) (hn : 0 ≤ T) (hc : 2*c≤1)
    (h : T≤A+c*T) : T≤2*A := by
  have H := Rat.mul_le_mul_of_nonneg_right hc hn
  grind

/-- Separately scaled upper costs can be spent against a common rate. -/
theorem absorbTwoExponentCosts (budget a b rate : Nat) (ha : 4*a≤budget)
    (hb : 4*b≤budget) (hr : budget≤rate) : 2*(a+b)≤rate := by omega

def binaryMask : List Bool → List Bool → Nat
 | [],[] => 1
 | [],_::_ => 0
 | _::_,[] => 0
 | a::as,b::bs => if a=b then binaryMask as bs else 0

/-- Restricting the two-half Fourier example to sign phases produces an
identity evaluation table for every word length, hence a positive diagonal
minor after multiplication by the nonzero first-coordinate window. -/
theorem entireCubeDiagonal (as bs : List Bool) :
    binaryMask as bs=(if as=bs then 1 else 0) := by
  induction as generalizing bs with
  | nil => cases bs <;> simp [binaryMask]
  | cons a as ih =>
    cases bs with
    | nil => simp [binaryMask]
    | cons b bs =>
      by_cases h : a=b
      · subst b; simp [binaryMask,ih]
      · simp [binaryMask,h]

theorem positiveCubeDiagonal (w : List Bool → Nat) (h : ∀u, 0<w u)
    (as : List Bool) : 0<w as*binaryMask as as := by simp [entireCubeDiagonal,h]

/-- Even many rooted positions do not multiply a charge averaging constant:
cleared two-row Parseval with genuine signed input, including cancelling rows. -/
theorem walshCellEnergy (a b : Int) :
    (a+b)^2+(a-b)^2=2*(a^2+b^2) := by grind

#print axioms oneOrTwoReplacements
#print axioms orderedTensorTelescope
#print axioms uniformVerticalAbsorption
#print axioms absorbTwoExponentCosts
#print axioms entireCubeDiagonal
#print axioms positiveCubeDiagonal
#print axioms walshCellEnergy
end Bgs.NativeGrowingShoreTransferFinite
