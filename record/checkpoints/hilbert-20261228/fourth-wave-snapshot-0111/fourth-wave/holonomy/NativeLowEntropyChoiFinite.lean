import Std

/-! Finite algebraic guards; not a formalization of Gibbs ergodic entropy,
conditional nonatomicity, Egorov or actual unitary realization. -/
namespace Bgs.NativeLowEntropyChoiFinite

/-- Adding the last small factor entropy increment is the residual deficit
of the preceding intermediate factor. -/
theorem precedingFactorResidual (full before increment eps : Int)
    (h : full = before+increment) (hi : 0 < increment) (he : increment < eps) :
    0 < full-before ∧ full-before < eps := by omega

/-- Relative independent product entropy equals source entropy plus residual. -/
theorem refinedJoiningEntropy (source factor residual : Int)
    (h : source = factor+residual) :
    factor+2*residual = source+residual := by omega

/-- A strictly small residual excludes the larger canonical entropy. -/
theorem notCanonicalMaximum (source residual canonicalGap : Int)
    (h : residual < canonicalGap) :
    source+residual < source+canonicalGap := by omega

/-- Finite-dimensional counterpart of the exact shifted common-sum expression. -/
theorem shiftedTwoShoreSum (a b c d x y t : Int) :
    a*x+b*(t-x)-c*y-d*(t-y) =
      (a-b)*x+(d-c)*y+(b-d)*t := by
  rw [Int.mul_sub, Int.mul_sub, Int.sub_mul, Int.sub_mul, Int.sub_mul]
  omega

/-- Simultaneous zero of the three integer differences is exactly common dates. -/
theorem zeroDifferences (a b c d : Int) (h1 : a-b=0) (h2 : d-c=0) (h3 : b-d=0) :
    a=b ∧ b=c ∧ c=d := by omega

end Bgs.NativeLowEntropyChoiFinite

