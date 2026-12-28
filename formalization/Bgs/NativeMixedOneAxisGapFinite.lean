import Lean

/-! Exact finite ingredients of TRACE-2058. The literal second-jet
Fourier constants, bracket lattice, and strict Taylor error budget
are checked. No smooth Lie-group or quantum asymptotic statement is
purportedly formalized by these finite lemmas. -/
namespace Bgs.NativeMixedOneAxisGapFinite

def cmul (a b : Rat × Rat) : Rat × Rat :=
  (a.1*b.1-a.2*b.2,a.1*b.2+a.2*b.1)
def cadd (a b : Rat × Rat) : Rat × Rat := (a.1+b.1,a.2+b.2)
def cscale (a : Rat × Rat) (s : Rat) : Rat × Rat := (a.1*s,a.2*s)
def r (h : Int) : Rat :=
  if h=0 then 1 else if h=1 ∨ h= -1 then 1/2
  else if h=7 ∨ h= -7 then -1/2
  else if h=6 ∨ h= -6 ∨ h=8 ∨ h= -8 then -1/4 else 0
def gHorizontal (h : Int) : Rat × Rat :=
  ((if h=7 ∨ h= -7 then 1/2 else 0) + r h / 10,
    -(r (h-1)-r (h+1))/200)
def gVertical (h : Int) : Rat × Rat :=
  cscale (-3/1000,-4/1000) ((if h%2=0 then 1 else -1)*r h)
def sumC (n : Int) : Rat × Rat :=
  (List.range 19).foldl
    (fun s i =>
      let h : Int := (Int.ofNat i)-9
      cadd s (cscale (cmul (gHorizontal h) (gVertical (n-h))) (Rat.ofInt h)))
    (0,0)

-- Exact finite convolution identities; division avoided in the statement.
theorem secondJetFourier :
    sumC 0 = cmul (gVertical 0) (0,1/400) ∧
    sumC 1 = cmul (gVertical 1) (-1/20,1/400) ∧
    sumC 6 = cmul (gVertical 6) (7,21/400) := by native_decide

theorem secondJetImagMismatch :
    (21/400 : Rat)-(1/400)=1/20 := by native_decide

def Ltr (k : Int × Int) : Int × Int :=
  (3*k.1-2*k.2,-4*k.1+3*k.2)
def det (a b : Int × Int) : Int := a.1*b.2-a.2*b.1

-- The first-jet average in the vertical-axis proof has no carrier:
-- active vertical frequencies have second coordinate ±1, and
-- no such transformed mode can have second coordinate zero.
theorem nonzeroVerticalCarrier (n q : Int) (hq : q=1 ∨ q= -1) :
    (Ltr (n,q)).2 ≠ 0 := by
  rcases hq with h | h <;> simp [h,Ltr] <;> omega

theorem horizontalTriangle :
    Ltr (1,0) = (3,-4) ∧ Ltr (6,1) = (16,-21) ∧
    Ltr (7,1) = (19,-25) ∧ det (Ltr (1,0)) (Ltr (6,1))=1 := by decide

theorem bracketPath (n : Int) :
    det (Ltr (1,0)) (Ltr (n,1)) = 1 ∧
    det (Ltr (n,1)) (Ltr (-1,0)) = 1 := by
  unfold det Ltr
  constructor <;> grind

-- Uniform upper budget on the third derivative and the two cubic
-- shear error terms, all using the conservative source constants.
theorem thirdJetBudget :
    (30 : Nat)*(30*10^8+3*10^4*10^7)+10^4*(30*10^7+10^4*10^4)<10^14 ∧
    (7*10^16+2*10^25 : Nat)<10^28 := by decide

def tau : Rat := 1/10^80
theorem literalPhaseBudget :
    (6/20 : Rat)*tau-2*10^35*tau*tau>tau/4 ∧
    (12*10^35 : Rat)*tau*tau<tau/100 ∧ tau/4-tau/100>tau/5 := by native_decide

end Bgs.NativeMixedOneAxisGapFinite
