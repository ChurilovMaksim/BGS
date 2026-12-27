import Std
import Std.Tactic

/-! Narrow exact rational 2×2 projector arithmetic and scalar error bounds.
The homoclinic limit, spectral projection estimate and group correction
obstruction are separate analytic proof steps. -/
namespace Bgs.FiniteCharacterHolonomyObstruction
structure M2 where
  a : Int
  b : Int
  c : Int
  d : Int
deriving DecidableEq

def mul (x y : M2) : M2 :=
  ⟨x.a*y.a+x.b*y.c, x.a*y.b+x.b*y.d,
   x.c*y.a+x.d*y.c, x.c*y.b+x.d*y.d⟩
def sub (x y : M2) : M2 := ⟨x.a-y.a,x.b-y.b,x.c-y.c,x.d-y.d⟩
def tr (x : M2) : M2 := ⟨x.a,x.c,x.b,x.d⟩
def twice (x : M2) : M2 := ⟨2*x.a,2*x.b,2*x.c,2*x.d⟩
-- Twice the two rational projectors, clearing denominators.
def f : M2 := ⟨0,0,0,2⟩
def g : M2 := ⟨1,-1,-1,1⟩
def c : M2 := sub (mul f g) (mul g f)

theorem projectors : mul f f = twice f ∧ mul g g = twice g := by decide
theorem scatteringCommSquare : mul (tr c) c = (⟨4,0,0,4⟩ : M2) := by decide

theorem perturbationMargin (p k : Int) (hp : 0 < p) (hk : 0 ≤ k) :
    0 < 128*k+4*p := by omega

#print axioms projectors
#print axioms scatteringCommSquare
#print axioms perturbationMargin
end Bgs.FiniteCharacterHolonomyObstruction
