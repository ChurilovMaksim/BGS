import Lean

/-! Finite algebraic kernels for the self-translation Bott/roughness
obstruction. Functional calculus, semiclassical compactness, trace-norm
geodesics and quantum mixing remain analytic. -/
namespace Bgs.NativeSelfTranslationBottRoughFinite

/-- An integer index within strict unit distance of the prescribed integer
is exactly that integer (scaled version of trace-log stability). -/
theorem integerIndexStable (b p : Int) (h1 : -1 < b-p) (h2 : b-p < 1) : b=p := by omega

/-- Fixed labels of a nonzero shift have the prescribed cost. The total
nonnegative sum then bounds the number of such labels times |p|. -/
theorem fixedTransportCost (p r : Nat) (other : List Nat) :
  r*p ≤ (List.replicate r p ++ other).sum := by
  simp [List.sum_append]

/-- Ordinary trace N cancels the 1/N scalar angular translation precisely
at the numerator level. -/
theorem traceRotationNumerator (n p : Nat) (h : 0<n) :
  (n*p)/n=p := by
  exact Nat.mul_div_right p h

/-- The selected inverse permutation commutator winds when the original
angle difference differs from the target shift by the signed residual. -/
theorem signedDisplacement (x y p e n w : Int) (h : y-x-p=e+n*w) :
  y-x=p+e+n*w := by omega

end Bgs.NativeSelfTranslationBottRoughFinite

#print axioms Bgs.NativeSelfTranslationBottRoughFinite.integerIndexStable
#print axioms Bgs.NativeSelfTranslationBottRoughFinite.fixedTransportCost
#print axioms Bgs.NativeSelfTranslationBottRoughFinite.traceRotationNumerator
#print axioms Bgs.NativeSelfTranslationBottRoughFinite.signedDisplacement
