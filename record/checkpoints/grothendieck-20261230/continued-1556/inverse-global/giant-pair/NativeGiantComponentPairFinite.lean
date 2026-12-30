import Lean
/-! Finite algebraic constituents; the native flatness, graph contraction,
   Möbius count, analytic series and asymptotic estimates are not formalized. -/
namespace Bgs.NativeGiantComponentPairFinite

theorem coreEdgeCount (ds : List Nat) (h : ∀ a ∈ ds, 2 ≤ a) : 2*ds.length ≤ ds.sum := by
  induction ds with
  | nil => simp
  | cons a t ih =>
    have ha := h a (by simp)
    have ht : ∀ b ∈ t, 2 ≤ b := by intro b hb; exact h b (by simp [hb])
    have h' := ih ht
    simp only [List.length_cons, List.sum_cons]
    omega

theorem noLoopAtNonisolatedDegreeOne (loop other : Nat) (h : loop+other=1) (h' : 1≤other) : loop=0 := by omega

theorem clockMerge (r s rest total : Nat) (h : r+s+rest=total) : rest+(r+s)=total := by omega

theorem denseSparseCoverage (k m : Nat) (h : 1≤k) : 2*k-1≤m ∨ m≤2*k-2 := by omega

theorem deletionPairAlgebra (f b : Rat) : f*f-(f-b)*(f-b)=2*f*b-b*b := by grind

theorem zeroContrastTwoComponents (a0 b0 a1 b1 : Rat) (ha : a0=0) (hb : b0=0) : a0*b1+a1*b0=0 := by grind

theorem singleCompletionDerivative (a0 a1 c0 c1 : Rat) (ha : a0=0) (hc : c0=1) : a1*c0+a0*c1=a1 := by grind

#print axioms coreEdgeCount
#print axioms noLoopAtNonisolatedDegreeOne
#print axioms clockMerge
#print axioms denseSparseCoverage
#print axioms deletionPairAlgebra
#print axioms zeroContrastTwoComponents
#print axioms singleCompletionDerivative
end Bgs.NativeGiantComponentPairFinite
