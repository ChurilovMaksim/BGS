import Lean

/-! Exact scalar kernels for the native contrast small-ball theorem.
The Fourier/Gaussian smoothing, analytic atom argument and native Hilbert
space estimates are mathematical proofs in the companion note. -/
namespace Bgs.NativeContrastSmallballFinite

theorem sumNonneg (w : List Rat) (hw : ∀ x ∈ w, 0 ≤ x) : 0 ≤ w.sum := by
  induction w with
  | nil => simp
  | cons x w ih =>
    have hx : 0 ≤ x := hw x (by simp)
    have ht : ∀ y ∈ w, 0 ≤ y := by
      intro y hy
      exact hw y (by simp [hy])
    have hv := ih ht
    simp [List.sum_cons]
    grind

/-- Gaussian contrast characteristic product: the nonnegative product
dominates one plus the sum of its nonnegative increments. -/
theorem prodLinear (w : List Rat) (a : Rat) (ha : 0 ≤ a)
    (hw : ∀x ∈w, 0 ≤ x) :
    1+a*w.sum ≤ (w.map (fun x => 1+a*x)).prod := by
  induction w with
  | nil => simp; grind
  | cons x w ih =>
    have hx : 0 ≤ x := hw x (by simp)
    have ht : ∀ y ∈ w, 0 ≤ y := by
      intro y hy
      exact hw y (by simp [hy])
    have hv := ih ht
    have hs := sumNonneg w ht
    have hp := Rat.mul_nonneg (Rat.mul_nonneg ha hx) (Rat.mul_nonneg ha hs)
    have hh := Rat.mul_le_mul_of_nonneg_left hv
      (show 0 ≤ 1+a*x by
        have := Rat.mul_nonneg ha hx
        grind)
    simp [List.sum_cons,List.prod_cons]
    grind

/-- Balancing the Gaussian smoothing error: for b<=1, a=1/L<=b^5,
the numerator over b^4 is at most 2b. -/
theorem smoothingNumerator (a b : Rat) (ha : 0 ≤ a)
    (hb : 0 ≤ b) (h1 : b ≤ 1) (hscale : a ≤ b*b*b*b*b) :
    a*b*b+a ≤ 2*(b*b*b*b*b) := by
  have h0 := Rat.mul_le_mul_of_nonneg_left h1 ha
  have h := Rat.mul_le_mul_of_nonneg_right h0 hb
  have hab := Rat.mul_le_mul_of_nonneg_left h1 ha
  grind

/-- Relative replacement errors on normalized local filters. -/
theorem normalizedCaps (S t c : Rat) (hS : 0 < S) :
    (t*t/S)*(c*S)+(t*t*t*t/(S*S))*(c*S*S)=c*(t*t+t*t*t*t) := by
  have hn : S ≠ 0 := Rat.ne_of_gt hS
  have hnn : S*S ≠ 0 := by grind
  have h1 := Rat.div_mul_cancel (a := t*t) hn
  have h2 := Rat.div_mul_cancel (a := t*t*t*t) hnn
  grind

#print axioms prodLinear
#print axioms smoothingNumerator
#print axioms normalizedCaps
end Bgs.NativeContrastSmallballFinite
