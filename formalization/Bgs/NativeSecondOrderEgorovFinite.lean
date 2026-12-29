import Lean

/-! Narrow discrete weighted Fourier kernels only. The analytic sine bound,
unitary matrix estimates, eigenangle velocity and QE limit remain analytic. -/
namespace Bgs.NativeSecondOrderEgorovFinite

theorem weightedNonzeroCoefficient (w a : Nat) (hw : 1 ≤ w) :
    a ≤ w*a := by
  simpa using Nat.mul_le_mul_right a hw

theorem weightedTailCoefficient (r w a : Nat) (hw : r ≤ w) :
    r*a ≤ w*a := Nat.mul_le_mul_right a hw

theorem weightedSumBound (xs : List (Nat × Nat))
    (h : ∀ p ∈ xs, 1 ≤ p.1) :
    (xs.map Prod.snd).sum ≤ (xs.map (fun p => p.1*p.2)).sum := by
  induction xs with
  | nil => simp
  | cons p ps ih =>
    simp only [List.map_cons, List.sum_cons]
    apply Nat.add_le_add
    · exact weightedNonzeroCoefficient p.1 p.2 (h p (by simp))
    · exact ih (by
        intro q hq
        exact h q (by simp [hq]))

end Bgs.NativeSecondOrderEgorovFinite

#print axioms Bgs.NativeSecondOrderEgorovFinite.weightedNonzeroCoefficient
#print axioms Bgs.NativeSecondOrderEgorovFinite.weightedTailCoefficient
#print axioms Bgs.NativeSecondOrderEgorovFinite.weightedSumBound
