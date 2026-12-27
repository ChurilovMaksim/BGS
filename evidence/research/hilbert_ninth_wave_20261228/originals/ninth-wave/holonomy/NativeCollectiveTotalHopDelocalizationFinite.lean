import Std

/-! Exact finite arithmetic guards of the literal collective stripe and
weighted dyadic/exponent reasoning. Not a formalization of the smooth
degenerate classical gap or quantum delocalization theorem. -/
namespace Bgs.NativeCollectiveTotalHopDelocalizationFinite

def hop1 (a b : Int) : Int := 3*a-4*b
def hop2 (a b : Int) : Int := 17*a-24*b
def sourceHop (h : Int → Int → Int) (a : Fin 3) (b : Fin 19) : Int :=
  h ((a.val : Int)-1) ((b.val : Int)-9)

theorem directPosition :
  ∀ a : Fin 3, ∀ b : Fin 19, sourceHop hop1 a b= -4 → a.val=1 ∧ b.val=10 := by decide
theorem noSecondPosition :
  ∀ a : Fin 3, ∀ b : Fin 19, sourceHop hop2 a b≠ -4 := by decide
theorem directMixed :
  ∀ a : Fin 3, ∀ b : Fin 19, sourceHop hop1 a b=7 → a.val=2 ∧ b.val=8 := by decide
theorem directThird :
  ∀ a : Fin 3, ∀ b : Fin 19, sourceHop hop1 a b=3 → a.val=2 ∧ b.val=9 := by decide

theorem threeDirectionBasis :
  ((-4)+7 : Int)=3 ∧ (3-5 : Int)= -2 ∧
  ((-4)*(-5)-3*7 : Int)= -1 ∧
  ((-4)*(-2)-3*3 : Int)= -1 ∧
  (7*(-2)-(-5)*3 : Int)=1 := by decide

/-- Alpha=3/5 is one valid sample, beta=min(2−3alpha,1−alpha)=1/5.
One quarter of this exponent is spent on logarithmically many Sobolev
composition factors; the remaining three quarters is positive. -/
theorem sampleEgorovMargin : (2*5-3*3 : Nat)=1 := by decide
theorem sampleGridMargin : (5-3 : Nat)=2 := by decide
theorem logCompositionBudget : (4-1 : Nat)=3 := by decide
theorem dyadicRelativeWeight : (2^2 : Nat)=4 := by decide

end Bgs.NativeCollectiveTotalHopDelocalizationFinite
