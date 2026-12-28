import Lean

/-! Finite algebraic kernels only. No analytic Lie-flow limit, invariant measure,
quantum Egorov theorem or asymptotic spectral gap is formalized here. -/
namespace Bgs.NativeAllDegreeTranslationGroupFinite

def det (a b : Int × Int) : Int := a.1*b.2-a.2*b.1

theorem horizontalStep (m : Int) (s : Int) (hs : s=1 ∨ s= -1) :
    det (m,s) (1,0) ≠ 0 := by
  rcases hs with h|h <;> simp [det,h]

theorem verticalStep (m n : Int) (hm : m≠0) :
    det (m,n) (0,1) ≠ 0 := by simpa [det] using hm

theorem horizontalAxis (m : Int) (hm : m≠0) :
    det (m,1) (0,-1) ≠ 0 := by simpa [det] using hm

theorem verticalAxis (n : Int) (hn : n≠0) :
    det (1,n) (-1,0) ≠ 0 := by simpa [det] using hn

theorem oneAxisObstruction (m n : Int) : det (m,0) (n,0)=0 := by simp [det]

/-- The conservative Fourier anchor error is below even the weakened margin. -/
theorem literalAnchorMargin :
  (2*10^10 : Rat)*(1/10^80)^2 < (1/1000 : Rat)*(1/10^80) := by native_decide

/-- For finite equal-label blocks, net charge zero implies equality of counts. -/
theorem balancedCounts (p q : Nat) (h : (p : Int)-(q : Int)=0) : p=q := by omega

end Bgs.NativeAllDegreeTranslationGroupFinite
