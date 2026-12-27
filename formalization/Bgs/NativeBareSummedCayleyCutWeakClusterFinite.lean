import Lean

/-! Finite algebraic cut identities, endpoint convention, and scaling. Hermitian
inertia, the native analytic orbit-support lemma, and the limit proof are not
Lean-formalized in this file. -/
namespace Bgs.NativeBareSummedCayleyCutWeakClusterFinite

-- Pole-free monotone scalar kernel: count the right endpoint, not the left.
theorem halfOpenCutCount (l r x : Int) (h : l<r) :
    (if l<x then (1 : Int) else 0) - (if r<x then 1 else 0) =
      (if l<x ∧ x≤r then 1 else 0) := by split <;> split <;> split <;> omega

-- Entrywise distributive bracket behind the Cayley numerator; X need not commute
-- with M. The independent variables stand for the corresponding products.
theorem cayleyBracket (z m zx xm : Rat) :
    (z-zx)-(m+xm)=(z-m)-(zx+xm) := by grind

-- Difference of two local counts equals difference of their cut defects.
theorem twoCutDifference (l r L R : Int) : (l-r)-(L-R)=(l-L)-(r-R) := by omega

-- Positive normalized square/correction scales, denominators cleared.
theorem mainScale (u n d : Rat) (h : d*n=u) : d^2*n^2=u^2 := by grind

theorem cubicCorrectionScale (u n d : Rat) (h : d*n=u) : (d^6*n^3)*n^3=u^6 := by grind

-- Finite convolution square at three cyclic sites; grouping uses no signs.
theorem threeCyclicConvolution (a b c : Rat) :
    (a*a+b*b+c*c)+(a*b+b*c+c*a)+(a*c+b*a+c*b)=(a+b+c)^2 := by grind

-- Same-label gap mass example: taking an arbitrary signed finite Fourier sum
-- does not alter the outer algebraic normalization.
theorem normalization (n : Nat) : 5*(41^n)=41*(5*41^(n-1)) ∨ n=0 := by
  cases n with
  | zero => exact Or.inr rfl
  | succ n => left; simp [Nat.pow_succ, Nat.mul_comm, Nat.mul_left_comm]

end Bgs.NativeBareSummedCayleyCutWeakClusterFinite
#print axioms Bgs.NativeBareSummedCayleyCutWeakClusterFinite.halfOpenCutCount
#print axioms Bgs.NativeBareSummedCayleyCutWeakClusterFinite.cayleyBracket
#print axioms Bgs.NativeBareSummedCayleyCutWeakClusterFinite.twoCutDifference
#print axioms Bgs.NativeBareSummedCayleyCutWeakClusterFinite.mainScale
#print axioms Bgs.NativeBareSummedCayleyCutWeakClusterFinite.cubicCorrectionScale
#print axioms Bgs.NativeBareSummedCayleyCutWeakClusterFinite.threeCyclicConvolution
#print axioms Bgs.NativeBareSummedCayleyCutWeakClusterFinite.normalization
