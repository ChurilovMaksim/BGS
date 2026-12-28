import Lean

/-! Finite algebraic kernels for the jet phase diagram. The all-size
commutator coefficient and the native nonzero shear recurrence are
formalized; no semiclassical limit, full jet group, or BGS theorem is. -/
namespace Bgs.NativeCouplingJetFiltrationFinite

structure Mat where
  a : Int
  b : Int
  c : Int
  d : Int
  deriving DecidableEq, Repr

def add (x y : Mat) : Mat := ⟨x.a+y.a,x.b+y.b,x.c+y.c,x.d+y.d⟩
def neg (x : Mat) : Mat := ⟨-x.a,-x.b,-x.c,-x.d⟩
def sub (x y : Mat) : Mat := add x (neg y)
def mul (x y : Mat) : Mat :=
  ⟨x.a*y.a+x.b*y.c,x.a*y.b+x.b*y.d,
   x.c*y.a+x.d*y.c,x.c*y.b+x.d*y.d⟩
def smul (v : Int) (x : Mat) : Mat := ⟨v*x.a,v*x.b,v*x.c,v*x.d⟩
def lie (x y : Mat) : Mat := sub (mul x y) (mul y x)

def zero : Mat := ⟨0,0,0,0⟩
def e : Mat := ⟨0,0,1,0⟩
def cat : Mat := ⟨3,4,2,3⟩
def icat : Mat := ⟨3,-4,-2,3⟩
def b : Mat := mul (mul cat e) icat

/-- Two jets of I+x t+u t², through ordinary matrix multiplication. -/
structure Jet2 where
  lin : Mat
  quad : Mat
  deriving DecidableEq

def jmul (x y : Jet2) : Jet2 :=
  ⟨add x.lin y.lin,add (add x.quad (mul x.lin y.lin)) y.quad⟩
def jinv (x : Jet2) : Jet2 := ⟨neg x.lin,sub (mul x.lin x.lin) x.quad⟩
def jcomm (x y : Jet2) : Jet2 := jmul (jmul x y) (jmul (jinv x) (jinv y))

/-- Arbitrary second-order input terms disappear in the commutator jet. -/
theorem commutatorJet (x y : Jet2) :
    jcomm x y = ⟨zero,lie x.lin y.lin⟩ := by
  rcases x with ⟨⟨a,b,c,d⟩,⟨aa,bb,cc,dd⟩⟩
  rcases y with ⟨⟨f,g,h,i⟩,⟨ff,gg,hh,ii⟩⟩
  simp only [jcomm,jmul,jinv,lie,sub,mul,add,neg,zero,
    Mat.mk.injEq,Jet2.mk.injEq]
  grind

theorem nativeTriple : mul (mul e b) e = smul (-16) e := by decide

/-- The nonzero two-step multiplier at every starting scalar. -/
theorem shearRecurrence (x : Int) :
    lie e (lie b (smul x e)) = smul (-32*x) e := by
  simp only [lie,sub,b,mul,add,neg,smul,cat,icat,e,Mat.mk.injEq]
  grind

/-- The even coefficient is nonzero whenever the odd coefficient is. -/
theorem firstBracketNonzero (x : Int) (h : x ≠ 0) :
    lie b (smul x e) ≠ zero := by
  intro heq
  have hh := congrArg Mat.a heq
  simp only [lie,sub,b,mul,add,neg,smul,cat,icat,e,zero] at hh
  omega

end Bgs.NativeCouplingJetFiltrationFinite
